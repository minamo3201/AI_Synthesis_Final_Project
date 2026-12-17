#!/usr/bin/env python3
"""Local fixture checks; never edits/replaces Solar-authored submission files."""
from __future__ import annotations

import json
import os
import struct
import subprocess
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SCRIPTS = ROOT / "skill/synthesis-report/scripts"


def png_1x1() -> bytes:
    def chunk(kind: bytes, payload: bytes) -> bytes:
        return struct.pack(">I", len(payload)) + kind + payload + struct.pack(">I", zlib.crc32(kind + payload) & 0xFFFFFFFF)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", 1, 1, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(b"\x00\x22\x88\xaa")) + chunk(b"IEND", b""))


def call(args: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(args, cwd=ROOT, text=True, encoding="utf-8", errors="replace", capture_output=True, check=False)


def main() -> int:
    fixture = ROOT / ".cache" / f"report-pipeline-fixture-{os.getpid()}"
    fixture.mkdir(parents=True)
    evidence = fixture / "evidence"
    evidence.mkdir()
    (evidence / "fixture.json").write_text(json.dumps({
        "measure": "yield", "stage": "R1", "molecule": "Metoprolol", "value": 12.34, "unit": "percentage points",
    }), encoding="utf-8")
    (evidence / "thermal.md").write_text("Epichlorohydrin boiling point 389.2 K.\n", encoding="utf-8")
    (fixture / "evidence_index.json").write_text(json.dumps({"evidence": {
        "fixture": {"files": ["evidence/fixture.json"]},
        "thermal": {"files": ["evidence/thermal.md"]},
    }}), encoding="utf-8")
    evidence_manifest = fixture / "evidence_manifest.json"
    evidence_manifest.write_text(json.dumps({"evidence_index": "evidence_index.json", "expected_outputs": []}), encoding="utf-8")
    model_manifest = fixture / "model_versions.json"
    model_manifest.write_text(json.dumps({"models": {"fixture_model": {
        "official_url": "https://example.org/model", "branch": "main", "commit": "0123456789abcdef",
    }} }), encoding="utf-8")
    identity_registry = fixture / "identity_registry.json"
    identity_registry.write_text(json.dumps({"identities": [{
        "id": "metoprolol", "display_name": "Metoprolol", "smiles": "COCCc1ccc(OCC(O)CNC(C)C)cc1", "required_in_identity_table": True,
    }]}), encoding="utf-8")
    stage_crosswalk = fixture / "stage_crosswalk.json"
    stage_crosswalk.write_text(json.dumps({"mappings": {
        "aizynthfinder": {"R1": "F2", "R2": "F1", "R3": None},
        "askcos_context_recommender": {"Step 2": "F1", "Step 3": "F2"},
        "parrot": {"Step 2": "F1", "Step 3": "F2"},
    }, "unverified_branch": {"product": "Epichlorohydrin", "status": "unverified_model_hypothesis", "patent_forward_step": None}}), encoding="utf-8")

    missing_args = call([sys.executable, str(SCRIPTS / "check_numbers.py")])
    assert missing_args.returncode == 2 and "--report" in missing_args.stderr and "--dir" in missing_args.stderr

    good = fixture / "good.md"
    good.write_text(
        "# Fixture NOT A SUBMISSION\n" + chr(0xAC00) * 220 + "\n"
        "AiZynthFinder retrosynthesis R1 maps to patent forward synthesis F2; R2 maps to F1. "
        "ASKCOS/Parrot Step 2 maps to F1 and Step 3 maps to F2. R and F use separate numbering. Evidence: stage_crosswalk.\n"
        "Official source https://example.org/model branch main commit 0123456789abcdef.\n"
        "Formula C15H25NO3; retrosynthesis R1/F2; PyTorch 2.10.0.\n"
        "Rendering glyphs: β-blocker, °C, Å.\n"
        "Epichlorohydrin R3 is an unverified model hypothesis with no patent step.\n"
        "| Material | SMILES | Evidence |\n|---|---|---|\n"
        "| Metoprolol | COCCc1ccc(OCC(O)CNC(C)C)cc1 | yield 12.34 percentage points, R1 | 〔근거: fixture〕\n"
        "![fixture](fixture.png)\n"
        "```powershell\npython run.py --input input.json\npython next.py --output result.json\n```\n",
        encoding="utf-8",
    )
    good_result = call([
        sys.executable, str(SCRIPTS / "check_numbers.py"), "--report", str(good), "--dir", str(evidence),
        "--manifest", str(evidence_manifest), "--project-root", str(fixture), "--stage-crosswalk", str(stage_crosswalk),
    ])
    assert good_result.returncode == 0, (good_result.stdout, good_result.stderr)

    converted_temperature = fixture / "converted_temperature.md"
    converted_temperature.write_text("Epichlorohydrin boiling point 116.05 °C 〔근거: thermal〕.\n", encoding="utf-8")
    converted_result = call([
        sys.executable, str(SCRIPTS / "check_numbers.py"), "--report", str(converted_temperature), "--dir", str(evidence),
        "--manifest", str(evidence_manifest), "--project-root", str(fixture), "--stage-crosswalk", str(stage_crosswalk),
    ])
    assert converted_result.returncode == 0, (converted_result.stdout, converted_result.stderr)

    wrong_unit = fixture / "wrong_unit.md"
    wrong_unit.write_text("Epichlorohydrin boiling point 389.2 °C 〔근거: thermal〕.\n", encoding="utf-8")
    wrong_unit_result = call([
        sys.executable, str(SCRIPTS / "check_numbers.py"), "--report", str(wrong_unit), "--dir", str(evidence),
        "--manifest", str(evidence_manifest), "--project-root", str(fixture), "--stage-crosswalk", str(stage_crosswalk),
    ])
    assert wrong_unit_result.returncode == 1 and '"status": "failed"' in wrong_unit_result.stdout

    wrong_value = fixture / "wrong_value.md"
    wrong_value.write_text("Reported yield 13.34 percentage points 〔근거: fixture〕.\n", encoding="utf-8")
    wrong_value_result = call([
        sys.executable, str(SCRIPTS / "check_numbers.py"), "--report", str(wrong_value), "--dir", str(evidence),
        "--manifest", str(evidence_manifest), "--project-root", str(fixture), "--stage-crosswalk", str(stage_crosswalk),
    ])
    assert wrong_value_result.returncode == 1 and "value_not_found_in_cited_sources" in wrong_value_result.stdout

    wrong_molecule = fixture / "wrong_molecule.md"
    wrong_molecule.write_text("Isopropylamine yield 12.34 percentage points 〔근거: fixture〕.\n", encoding="utf-8")
    wrong_molecule_result = call([
        sys.executable, str(SCRIPTS / "check_numbers.py"), "--report", str(wrong_molecule), "--dir", str(evidence),
        "--manifest", str(evidence_manifest), "--project-root", str(fixture), "--stage-crosswalk", str(stage_crosswalk),
    ])
    assert wrong_molecule_result.returncode == 1 and "molecule_context_mismatch" in wrong_molecule_result.stdout

    wrong_stage = fixture / "wrong_stage.md"
    wrong_stage.write_text("Metoprolol F2 yield 12.34 percentage points 〔근거: fixture〕.\n", encoding="utf-8")
    wrong_stage_result = call([
        sys.executable, str(SCRIPTS / "check_numbers.py"), "--report", str(wrong_stage), "--dir", str(evidence),
        "--manifest", str(evidence_manifest), "--project-root", str(fixture), "--stage-crosswalk", str(stage_crosswalk),
    ])
    assert wrong_stage_result.returncode == 1 and "reaction_stage_mismatch" in wrong_stage_result.stdout

    bad = fixture / "bad.md"
    bad.write_text("| Epichlorohydrin | forward F1 temperature 12.34 C 〔근거: fixture〕 |\n", encoding="utf-8")
    bad_result = call([
        sys.executable, str(SCRIPTS / "check_numbers.py"), "--report", str(bad), "--dir", str(evidence),
        "--manifest", str(evidence_manifest), "--project-root", str(fixture), "--stage-crosswalk", str(stage_crosswalk),
    ])
    assert bad_result.returncode == 1 and "unit_or_dimension_mismatch" in bad_result.stdout
    assert "molecule_context_mismatch" in bad_result.stdout and "reaction_stage_mismatch" in bad_result.stdout

    uncited = fixture / "uncited.md"
    uncited.write_text("Reported yield is 12.34 percentage points.\n", encoding="utf-8")
    uncited_result = call([
        sys.executable, str(SCRIPTS / "check_numbers.py"), "--report", str(uncited), "--dir", str(evidence),
        "--manifest", str(evidence_manifest), "--project-root", str(fixture),
    ])
    assert uncited_result.returncode == 1 and "missing_evidence_citation" in uncited_result.stdout

    content = call([
        sys.executable, str(SCRIPTS / "validate_report_content.py"), "--report", str(good), "--project-root", str(fixture),
        "--model-manifest", "model_versions.json", "--identity-registry", "identity_registry.json",
        "--report-manifest", "evidence_manifest.json", "--stage-crosswalk", "stage_crosswalk.json",
    ])
    assert content.returncode == 0, (content.stdout, content.stderr)

    (fixture / "fixture.png").write_bytes(png_1x1())
    docx, pdf = fixture / "fixture.docx", fixture / "fixture.pdf"
    numeric_audit, content_audit = fixture / "numeric_audit.json", fixture / "content_audit.json"
    submission_markdown = ROOT / "report/metoprolol_final.md"
    import hashlib
    submission_hash_before = hashlib.sha256(submission_markdown.read_bytes()).hexdigest()
    completed = call([
        sys.executable, str(SCRIPTS / "finalize_report.py"), "--report", str(good), "--dir", str(evidence),
        "--docx", str(docx), "--pdf", str(pdf), "--project-root", str(fixture), "--evidence-manifest", str(evidence_manifest),
        "--model-manifest", str(model_manifest), "--identity-registry", str(identity_registry), "--number-audit-json", str(numeric_audit),
        "--stage-crosswalk", str(stage_crosswalk), "--content-audit-json", str(content_audit), "--max-pages", "20",
        "--edge-timeout", "120", "--settle-timeout", "15",
    ])
    assert completed.returncode == 0, (completed.stdout, completed.stderr)
    assert all(path.is_file() for path in (docx, pdf, numeric_audit, content_audit))
    for step in ("validate_report_content", "check_numbers", "markdown_to_docx", "markdown_to_edge_pdf", "validate_report_package"):
        assert f"[{step}] exit=0" in completed.stdout
    assert '"status": "success"' in completed.stdout and '"pdf_pages": 1' in completed.stdout
    from docx import Document
    rendered_docx = Document(str(docx))
    assert all(len(table.columns) == 3 for table in rendered_docx.tables)
    assert "〔근거: fixture〕" in " ".join(cell.text for cell in rendered_docx.tables[0].rows[-1].cells)
    assert "python run.py --input input.json\npython next.py --output result.json" in "\n".join(p.text for p in rendered_docx.paragraphs)
    assert len(rendered_docx.inline_shapes) == 1
    assert "β-blocker" in "\n".join(p.text for p in rendered_docx.paragraphs) and "Å" in "\n".join(p.text for p in rendered_docx.paragraphs)
    from pypdf import PdfReader
    fixture_pdf_text = "\n".join(page.extract_text() or "" for page in PdfReader(str(pdf)).pages)
    assert "β-blocker" in fixture_pdf_text and "run.py" in fixture_pdf_text and "next.py" in fixture_pdf_text
    assert submission_hash_before == hashlib.sha256(submission_markdown.read_bytes()).hexdigest()
    print(json.dumps({"status": "pass", "checks": 6, "fixture_only": True, "submission_report_modified": False,
                      "fixture_root": str(fixture.relative_to(ROOT)), "pdf_pages": 1}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
