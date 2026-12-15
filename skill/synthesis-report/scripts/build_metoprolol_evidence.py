#!/usr/bin/env python3
"""Build derived Metoprolol comparison tables/figures from immutable run outputs."""
from __future__ import annotations

import csv
from datetime import date
import hashlib
import glob
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from rdkit import Chem
from rdkit.Chem import Draw

ROOT = Path(__file__).resolve().parents[3]
ASKCOS = ROOT / "results/model_smoke_tests/askcos"
PARROT = ROOT / "results/candidate_screening/parrot_candidate_conditions_2026-12-15.csv"
MOPAC = ROOT / "results/mopac_metoprolol/summary.json"
OUT = ROOT / "results/candidate_screening"
FIGS = OUT / "figures"
OUT.mkdir(parents=True, exist_ok=True)
FIGS.mkdir(parents=True, exist_ok=True)

REACTIONS = {
    "step2_o_alkylation": "COCCc1ccc(O)cc1.ClCC1CO1>>COCCc1ccc(OCC2CO2)cc1",
    "step3_epoxide_opening": "CC(C)N.COCCc1ccc(OCC2CO2)cc1>>COCCc1ccc(OCC(O)CNC(C)C)cc1",
}

def latest_response(label: str) -> Path:
    paths = sorted(ASKCOS.glob(f"{label}_response_*.json"))
    if not paths:
        raise FileNotFoundError(f"No ASKCOS response found for {label}")
    return paths[-1]

def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()

def validate_evidence() -> dict:
    checks = []
    for label in ("metoprolol_step2", "metoprolol_step3"):
        response = latest_response(label)
        status_paths = sorted(ASKCOS.glob("status_*.json"))
        matched = []
        for status_path in status_paths:
            status = json.loads(status_path.read_text(encoding="utf-8"))
            if status.get("response") == str(response.relative_to(ROOT)).replace("\\", "/"):
                matched.append((status_path, status))
        if len(matched) != 1:
            raise ValueError(f"Expected one status for {response}, found {len(matched)}")
        status_path, status = matched[0]
        raw = json.loads(response.read_text(encoding="utf-8"))
        if status.get("status") != "success" or sha256(response) != status.get("response_sha256") or len(raw) != 10:
            raise ValueError(f"ASKCOS integrity/status mismatch for {response}")
        checks.append({"evidence": str(response.relative_to(ROOT)), "status": "success", "response_count": len(raw), "sha256": sha256(response), "status_record": str(status_path.relative_to(ROOT))})
    summary = json.loads(MOPAC.read_text(encoding="utf-8"))
    for species in summary["species"]:
        output = ROOT / species["mopac_output"]
        if sha256(output) != species["mopac_output_sha256"]:
            raise ValueError(f"MOPAC output hash mismatch: {output}")
        text = output.read_text(encoding="utf-8", errors="replace")
        if "* JOB ENDED NORMALLY *" not in text or species["execution_status"] != "success" or float(species["gradient_norm"]) > 0.1:
            raise ValueError(f"MOPAC completion/gradient check failed: {output}")
        checks.append({"evidence": str(output.relative_to(ROOT)), "status": "success", "gradient_norm": species["gradient_norm"], "sha256": sha256(output)})
    result = {"status": "success", "date": date.today().isoformat(), "checks": checks, "interpretation": "Raw output hashes and recorded completion markers verified; no new model or MOPAC calculations were run."}
    (OUT / "metoprolol_evidence_validation.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return result

def read_parrot() -> dict[str, list[dict[str, str]]]:
    groups: dict[str, list[dict[str, str]]] = {v: [] for v in REACTIONS.values()}
    with PARROT.open(encoding="utf-8-sig", newline="") as f:
        current_reaction = ""
        for row in csv.DictReader(f):
            if row.get("rxn_smiles"):
                current_reaction = row["rxn_smiles"]
            if current_reaction in groups:
                normalized = dict(row)
                normalized["rxn_smiles"] = current_reaction
                groups[current_reaction].append(normalized)
    return groups

def reagent_names(agents: list[dict]) -> str:
    parts = []
    for a in agents:
        smi = a.get("smi_or_name", "")
        if a.get("role") == "REACTANT":
            continue
        parts.append(smi)
    return "; ".join(parts) if parts else "(no additional agent)"

def build_comparison() -> list[dict]:
    pg = read_parrot()
    rows = []
    for label, rxn in REACTIONS.items():
        ask_label = "metoprolol_step2" if label == "step2_o_alkylation" else "metoprolol_step3"
        ask_file = latest_response(ask_label)
        ask = json.loads(ask_file.read_text(encoding="utf-8"))
        par = sorted(pg[rxn], key=lambda r: int(r["top-k"].split("-")[-1]))
        if not par:
            raise ValueError(f"Parrot reaction not found: {rxn}")
        ptop = par[0]
        top = ask[0]
        rows.append({
            "step": label,
            "reaction_smiles": rxn,
            "askcos_top_agents_smiles": reagent_names(top.get("agents", [])),
            "askcos_temperature_raw": top.get("temperature"),
            "askcos_temperature_unit": "unknown in repository API output",
            "askcos_rank_score": top.get("score"),
            "askcos_top10_count": len(ask),
            "askcos_source": str(ask_file.relative_to(ROOT)),
            "parrot_top_solvent_smiles": ptop.get("solvent1", ""),
            "parrot_top_reagent_smiles": ptop.get("reagent1", ""),
            "parrot_rank_score": ptop.get("scores", ""),
            "parrot_top_k_count": len(par),
            "literature": (
                "US6252113B1: epichlorohydrin, aqueous 50% NaOH; ~50→60 °C; intermediate yield 80% theory, 98% GC purity"
                if label == "step2_o_alkylation" else
                "US6252113B1: isopropylamine in isopropanol, reflux 2–5 h; metoprolol base ~95% theory, 96% purity"
            ),
            "literature_url": "https://patents.google.com/patent/US6252113B1/en",
        })
    target = OUT / "metoprolol_model_patent_condition_comparison.csv"
    with target.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader(); w.writerows(rows)
    return rows

def structure_figure() -> None:
    try:
        font_title = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 24)
        font_label = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 19)
        font_note = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 16)
    except OSError:
        font_title = font_label = font_note = ImageFont.load_default()
    canvas = Image.new("RGB", (1600, 920), "white")
    d = ImageDraw.Draw(canvas)
    panels = [
        ("Step 1 · O-alkylation", [
            ("COCCc1ccc(O)cc1", "4-(2-methoxyethyl)phenol", 30),
            ("ClCC1CO1", "Epichlorohydrin", 430),
            ("COCCc1ccc(OCC2CO2)cc1", "Glycidyl ether intermediate", 1130),
        ], "Literature: aqueous NaOH; ~50→60 °C · isolated intermediate: 80% theory; 98% GC purity"),
        ("Step 2 · Epoxide opening", [
            ("COCCc1ccc(OCC2CO2)cc1", "Glycidyl ether intermediate", 30),
            ("CC(C)N", "Isopropylamine", 430),
            ("COCCc1ccc(OCC(O)CNC(C)C)cc1", "Metoprolol", 1130),
        ], "Literature: isopropanol reflux, 2–5 h · metoprolol base: ~95% theory; 96% purity"),
    ]
    for j, (title, mols, note) in enumerate(panels):
        y0 = 20 + j * 450
        d.text((25, y0), title, fill="#183153", font=font_title)
        for smi, label, x in mols:
            mol = Chem.MolFromSmiles(smi)
            if mol is None:
                raise ValueError(f"Invalid route figure SMILES: {smi}")
            molecule = Draw.MolToImage(mol, size=(320, 270), kekulize=True)
            canvas.paste(molecule, (x, y0 + 30))
            d.text((x, y0 + 305), label, fill="#222222", font=font_label)
        # reaction arrow between the second reactant and the product
        d.line((790, y0 + 165, 1060, y0 + 165), fill="#222222", width=4)
        d.polygon([(1060, y0 + 165), (1042, y0 + 155), (1042, y0 + 175)], fill="#222222")
        d.text((25, y0 + 370), note, fill="#333333", font=font_note)
    d.text((25, 900), "Source: US6252113B1. Model suggestions are hypotheses; patent yields are experimental literature data, not model outputs.", fill="#555555", font=font_note)
    canvas.save(FIGS / "metoprolol_two_step_route.png")

def mopac_figure() -> None:
    data = json.loads(MOPAC.read_text(encoding="utf-8"))
    species = data["species"]
    names = [x["id"] for x in species]
    names = {
        "metoprolol": "Metoprolol",
        "4_2_methoxyethyl_phenol": "4-(2-methoxyethyl)phenol",
        "epichlorohydrin": "Epichlorohydrin",
        "isopropylamine": "Isopropylamine",
        "metoprolol_glycidyl_ether_intermediate": "Glycidyl ether intermediate",
    } | {x["id"]: x["id"] for x in species if x["id"] not in {"metoprolol", "4_2_methoxyethyl_phenol", "epichlorohydrin", "isopropylamine", "metoprolol_glycidyl_ether_intermediate"}}
    names = [names[x["id"]] for x in species]
    homo = [float(x["homo_ev"]) for x in species]
    lumo = [float(x["lumo_ev"]) for x in species]
    dipole = [float(x["dipole_debye"]) for x in species]
    y = np.arange(len(names))
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.8), constrained_layout=True)
    axes[0].scatter(homo, y, label="HOMO", marker="o", color="#276FBF")
    axes[0].scatter(lumo, y, label="LUMO", marker="s", color="#F28E2B")
    axes[0].set_yticks(y, names); axes[0].invert_yaxis(); axes[0].set_xlabel("Energy (eV)")
    axes[0].set_title("PM7 orbital energies (isolated species)"); axes[0].legend()
    axes[1].barh(y, dipole, color="#59A14F")
    axes[1].set_yticks(y, names); axes[1].invert_yaxis(); axes[1].set_xlabel("Dipole moment (D)")
    axes[1].set_title("PM7 dipole moment")
    fig.suptitle("MOPAC PM7 gas-phase descriptor summary — not reaction energetics")
    fig.savefig(FIGS / "mopac_pm7_descriptors.png", dpi=180)
    plt.close(fig)

def write_report(rows: list[dict]) -> None:
    report_date = date.today().isoformat()
    lines = [
        "# Metoprolol 경로·조건 및 특허 수율 비교",
        "",
        f"작성: {report_date}. 최종 분석 대상은 사용자가 확정한 Metoprolol free base이며 stereochemistry는 입력에서 unspecified다. 특허 공정은 문헌 근거다.",
        "",
        "## 실제 실행 상태",
        "",
        "- AiZynthFinder 4.4.1 CPU 검색은 4개 후보 경로를 반환했고 상위 경로는 3단계, precursor 4/4 stock 표시, search score 0.98655였다. 반응 분류 표시는 Unrecognized다. search score는 수율·확률이 아니며 stock 표시는 구매 가능성 보증이 아니다.",
        "- ASKCOS context recommender: 기존 Docker 이미지와 로컬 가중치로 두 반응의 CPU API 추론을 각각 완료(HTTP 성공, 각 응답 10개). 원본 JSON과 상태/로그는 `results/model_smoke_tests/askcos/` 및 `logs/`에 있다.",
        "- Parrot: 별도 Linux CPU 실행에서 두 반응의 top-k 조건을 얻었다. 입력·환경·상태는 `results/candidate_screening/`에 기록되어 있다.",
        "- SynthEx live Metoprolol inference was not run. The official offline demo is simulated; its output is not treated as target inference. The configured Gemini 3.1 Pro Preview API model has no free tier and requires an account credential.",
        "- Yield-BERT and target-specific DRFP yield predictions were not run because the available checkpoint/data scope does not support these route reactions. Separate held-out benchmarks are reported only as benchmarks.",
        "- 추천 점수는 각 모델 내부 순위 점수이며 확률/수율이 아니다. 서로 다른 모델 점수끼리 크기를 비교하지 않는다.",
        "- ASKCOS 응답 온도 단위와 조성량 단위는 저장소 API 응답에서 확인되지 않아 원시 숫자로만 보존한다.",
        "- 이번 Parrot 조건 설정은 temperature prediction을 비활성화했으므로 온도값이 없다. 이를 누락이나 0으로 읽지 않는다.",
        "",
        "## 비교",
        "",
        "| 단계 | ASKCOS top-1 | Parrot top-1 | 특허 문헌 |",
        "|---|---|---|---|",
    ]
    for r in rows:
        lines.append(f"| {r['step']} | agents `{r['askcos_top_agents_smiles']}`, raw T `{r['askcos_temperature_raw']}`, rank `{r['askcos_rank_score']}` | solvent `{r['parrot_top_solvent_smiles']}`, reagent `{r['parrot_top_reagent_smiles']}`, rank `{r['parrot_rank_score']}` | {r['literature']} |")
    lines += [
        "",
        "ASKCOS step 2의 물/NaOH 추천은 특허의 수성 NaOH 환경과 질적으로 부합한다. Parrot은 물과 수산화나트륨을 반환한다. ASKCOS step 3은 추가 agent가 없는 조건을 1위로 반환했지만, Parrot은 isopropanol을 top solvent로 반환해 US6252113B1의 isopropanol reflux 사례와 질적으로 부합한다. 모델은 온도·시간·투입량 전체를 문헌 공정 그대로 재현한 것이 아니다.",
        "",
        "## 특허 실험 수율의 범위",
        "",
        "US6252113B1 working example: p-(2-methoxyethyl)phenol and epichlorohydrin (~1.45 eq) in water are heated to ~50°C; 50% NaOH (~1.4 eq) is added over 3 h as the mixture rises to ~60°C, then stirred 1 h. Reduced-pressure distillation gives the glycidyl ether at 80% theoretical yield and 98% GC purity. Step 2 combines the epoxide with isopropanol and isopropylamine (3–6 eq), refluxes 2–5 h, and reports metoprolol base at ~95% theoretical yield and 96% purity. These are patent experimental values, not model predictions. Do not convert a succinate-process overall yield from another patent into a step yield.",
        "",
        "## 반응식과 MOPAC 그림",
        "",
        "![두 단계 모델 비교 경로](../results/candidate_screening/figures/metoprolol_two_step_route.png)",
        "",
        "![MOPAC PM7 descriptor](../results/candidate_screening/figures/mopac_pm7_descriptors.png)",
        "",
        "![MOPAC PM7 3D geometry](../results/metoprolol/figures/metoprolol_mopac_pm7_3d.png)",
        "",
        "MOPAC는 다섯 중성 분자의 기체상 PM7 geometry/descriptors를 최적화한 계산이다. 그림의 orbital energy와 dipole은 route feasibility, reaction barrier, BP/MP, 수율을 뜻하지 않는다. 서로 다른 분자 조성의 heat of formation을 직접 빼서 반응 에너지로 만들지 않았다.",
        "",
        "## EPI Suite 물성 추정",
        "",
        "EPI Suite web beta API의 실제 MPBPWIN v1.44 계산(HTTP 200)은 neutral free-base 입력에 대해 selected estimated MP 116.15°C (Joback 152.53°C; Gold/Ogle 97.97°C; arithmetic mean 125.25°C), selected BP 362.44°C, selected vapor pressure at 25°C 2.877e-7 mmHg를 반환했다. 추정 MP가 25°C보다 높아 neutral free base가 상온에서 고체일 가능성을 시사하지만, 이는 모델값에서의 추론이며 실측 상태 판정이 아니다. 이는 측정값이 아닌 screening estimates다. service API는 degraded request handling 상태를 표시했고, salt/polymorph/실험 압력 효과를 반영한 결과가 아니다. 원본 응답과 SHA-256은 `results/epi_suite_metoprolol/`에 있다.",
        "",
        "## 재현 파일",
        "",
        "- 비교 데이터: `results/candidate_screening/metoprolol_model_patent_condition_comparison.csv`",
        "- ASKCOS 원본 응답: 비교 CSV의 `askcos_source` 참조",
        "- 입력: `skill/synthesis-report/inputs/askcos_metoprolol_step2_fp.json`, `askcos_metoprolol_step3_fp.json`",
        "- 생성 스크립트: `skill/synthesis-report/scripts/build_metoprolol_evidence.py`",
        "- 범용 구조·결과 폴더 준비: `skill/synthesis-report/scripts/prepare_target.py`; 미실행 모델은 `not_run`으로 기록한다.",
        "- 기존 MOPAC 3D 구조 export: `skill/synthesis-report/scripts/render_mopac_geometry.py`; 입력은 기존 `.out` 최종 좌표이며 계산을 재실행하지 않는다.",
        "- 특허: [US6252113B1](https://patents.google.com/patent/US6252113B1/en), [US20090247642A1](https://patents.google.com/patent/US20090247642A1/en)",
        "",
    ]
    (ROOT / f"report/metoprolol_model_patent_comparison_{report_date}.md").write_text("\n".join(lines), encoding="utf-8")

def main() -> None:
    validation = validate_evidence()
    rows = build_comparison()
    structure_figure()
    mopac_figure()
    write_report(rows)
    report_path = f"report/metoprolol_model_patent_comparison_{date.today().isoformat()}.md"
    print(json.dumps({"status": "success", "steps": len(rows), "evidence_checks": len(validation["checks"]), "outputs": [str((OUT / "metoprolol_model_patent_condition_comparison.csv").relative_to(ROOT)), "results/candidate_screening/metoprolol_evidence_validation.json", "results/candidate_screening/figures/metoprolol_two_step_route.png", "results/candidate_screening/figures/mopac_pm7_descriptors.png", report_path]}, ensure_ascii=False))

if __name__ == "__main__":
    main()
