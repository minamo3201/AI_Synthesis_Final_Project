#!/usr/bin/env python3
"""Audit report numeric claims against cited, target-specific source files.

Unlike the former global number-presence check, this checker resolves evidence
aliases from the project's evidence manifest, checks each value in cited files,
and compares claim measure/unit, molecule, and reaction-stage context. It never
turns an unsupported or ambiguous claim into a pass. Every factual numeric line
must cite one or more aliases using ``〔근거: alias1, alias2〕``.
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from dataclasses import asdict, dataclass
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[3]
TEXT_SUFFIXES = {".json", ".jsonl", ".csv", ".tsv", ".md", ".txt", ".log", ".yaml", ".yml"}
CITATION = re.compile(r"〔\s*근거\s*:\s*([^〕]+)〕", re.IGNORECASE)
URL = re.compile(r"https?://\S+", re.IGNORECASE)
MARKDOWN_LINK = re.compile(r"!?\[[^\]]*\]\([^)]*\)")
DATE = re.compile(r"(?<!\d)(?:19|20)\d{2}[-/.]\d{1,2}(?:[-/.]\d{1,2})?(?!\d)")
ISO_DATETIME = re.compile(r"\b(?:19|20)\d{2}-\d{2}-\d{2}[T ]\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:?\d{2})?\b")
PATENT_ID = re.compile(r"\b(?:US|WO|EP)\d{5,}[A-Z]?\d*\b", re.IGNORECASE)
VERSION = re.compile(r"(?<![\w])\d+(?:\.\d+){2,3}(?![\w])")
NAMED_VERSION = re.compile(r"\b(?:python|cpython|pytorch|transformers|docker|opencode|pi|feynman|mopac|drfp|aizynthfinder|uv)\s+v?\d+(?:\.\d+){1,3}\b", re.IGNORECASE)
HEX_ID = re.compile(r"(?<![\w.])(?=[0-9a-f]{7,40}(?![A-Za-z0-9]))(?=[0-9a-f]*[a-f])[0-9a-f]{7,40}(?![A-Za-z0-9])|(?<![\w.])[0-9a-f]{8}-[0-9a-f-]{20,}(?![A-Za-z0-9])", re.IGNORECASE)
NUMBER = re.compile(r"(?<![\w])[-−+]?\d{1,3}(?:,\d{3})+(?:\.\d+)?(?:[eE][-+]?\d+)?|(?<![\w])[-−+]?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?")
FENCE = re.compile(r"^\s*(```|~~~)")

MOLECULES: dict[str, tuple[str, ...]] = {
    "metoprolol": ("metoprolol",),
    "glycidyl_ether": ("glycidyl ether",),
    "epichlorohydrin": ("epichlorohydrin",),
    "methoxyethyl_phenol": ("4-(2-methoxyethyl)phenol", "p-(2-methoxyethyl)phenol"),
    "isopropylamine": ("isopropylamine",),
    "isopropanol": ("isopropanol", "2-propanol"),
    "methanol": ("methanol",),
    "water": ("water",),
    "chloroperoxybenzoic_acid": ("chloroperoxybenzoic acid", "3-chloroperoxybenzoic acid"),
    "allyl_chloride": ("allyl chloride",),
}
MOLECULE_SMILES = {
    "metoprolol": ("COCCc1ccc(OCC(O)CNC(C)C)cc1",),
    "glycidyl_ether": ("COCCc1ccc(OCC2CO2)cc1",),
    "epichlorohydrin": ("ClCC1CO1",),
    "methoxyethyl_phenol": ("COCCc1ccc(O)cc1",),
    "isopropylamine": ("CC(C)N",),
    "isopropanol": ("CC(C)O",),
    "chloroperoxybenzoic_acid": ("O=C(OO)c1cccc(Cl)c1",),
    "allyl_chloride": ("C=CCCl",),
}


@dataclass(frozen=True)
class SourceLine:
    alias: str
    path: str
    line: int
    text: str


def safe_project_path(root: Path, rel: str) -> Path | None:
    raw = Path(rel)
    if raw.is_absolute() or ".." in raw.parts:
        return None
    path = (root / raw).resolve()
    try:
        path.relative_to(root.resolve())
    except ValueError:
        return None
    return path


def as_paths(value: Any) -> list[str]:
    if isinstance(value, str):
        return [value]
    if isinstance(value, list):
        return [v for v in value if isinstance(v, str)]
    return []


def build_aliases(root: Path, manifest_path: Path, evidence_dir: Path) -> tuple[dict[str, list[Path]], list[str]]:
    errors: list[str] = []
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8-sig"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        return {}, [f"cannot_read_manifest:{exc}"]
    index_rel = manifest.get("evidence_index")
    index_path = safe_project_path(root, index_rel) if isinstance(index_rel, str) else None
    if not index_path or not index_path.is_file():
        return {}, [f"evidence_index_missing:{index_rel}"]
    try:
        index = json.loads(index_path.read_text(encoding="utf-8-sig"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        return {}, [f"cannot_read_evidence_index:{exc}"]

    aliases: dict[str, list[Path]] = {}

    def add(alias: str, value: Any) -> None:
        refs: list[str] = []
        if isinstance(value, dict):
            refs.extend(as_paths(value.get("files")))
            refs.extend(as_paths(value.get("related_evidence")))
        else:
            refs.extend(as_paths(value))
        found: list[Path] = []
        for rel in refs:
            path = safe_project_path(root, rel)
            if path is None:
                errors.append(f"unsafe_source_path:{alias}:{rel}")
            elif path.is_file():
                found.append(path)
            elif path.is_dir():
                found.extend(p for p in path.rglob("*") if p.is_file() and p.suffix.lower() in TEXT_SUFFIXES)
            else:
                errors.append(f"missing_source:{alias}:{rel}")
        aliases[alias] = list(dict.fromkeys(found))

    evidence = index.get("evidence", {})
    if isinstance(evidence, dict):
        for alias, value in evidence.items():
            add(alias, value)
    extra = index.get("additional_analyses", {})
    if isinstance(extra, dict):
        for alias, value in extra.items():
            add(alias, value)

    aliases["target_input"] = [p for p in [safe_project_path(root, manifest.get("target", {}).get("input", ""))] if p and p.is_file()]
    aliases["model_versions"] = [p for p in [safe_project_path(root, "results/metoprolol/model_versions.json")] if p and p.is_file()]
    aliases["patent"] = [p for p in [safe_project_path(root, "report/metoprolol_model_patent_comparison_2026-12-16.md")] if p and p.is_file()]
    aliases["report_generation"] = [
        p for p in (
            safe_project_path(root, "logs/final_report_quality_audit_2026-12-16.md"),
            safe_project_path(root, "AGENTS.md"),
            safe_project_path(root, "skill/synthesis-report/SKILL.md"),
            safe_project_path(root, "skill/synthesis-report/scripts/finalize_report.py"),
            safe_project_path(root, "skill/synthesis-report/scripts/validate_report_package.py"),
        ) if p and p.is_file()
    ]
    reasoning_files = [
        safe_project_path(root, "report/solar_reasoning_comparison_2026-12-16.md"),
        safe_project_path(root, "report/solar_reasoning_comparison_2026-12-16.csv"),
        safe_project_path(root, "logs/solar_reasoning_comparison_2026-12-16"),
    ]
    aliases["reasoning_comparison"] = []
    for path in reasoning_files:
        if path and path.is_file() and path.suffix.lower() in TEXT_SUFFIXES:
            aliases["reasoning_comparison"].append(path)
        elif path and path.is_dir():
            aliases["reasoning_comparison"].extend(p for p in path.rglob("*") if p.is_file() and p.suffix.lower() in TEXT_SUFFIXES)
    if evidence_dir.is_dir():
        aliases["target_evidence"] = [p for p in evidence_dir.rglob("*") if p.is_file() and p.suffix.lower() in TEXT_SUFFIXES]
    return aliases, errors


def source_records(alias: str, paths: list[Path], root: Path, crosswalk: dict[str, Any]) -> list[SourceLine]:
    records: list[SourceLine] = []

    def add_json_objects(value: Any, rel: str, parent: str = "", line_number: int = 1) -> int:
        identity_keys = {"name", "chemicalname", "compound", "material", "molecule", "species", "species_id", "id", "smiles", "smi_or_name", "canonical_smiles", "stage", "step", "reaction", "product", "target", "task", "role", "unit", "units", "measure", "metric", "property"}
        associated_keys = {"agents", "reactants", "products", "components", "participants"}

        def nested_identity(item: Any) -> list[str]:
            found: list[str] = []
            if isinstance(item, dict):
                for key, child in item.items():
                    if key.casefold() in identity_keys and child is not None and not isinstance(child, (dict, list)):
                        found.append(f"{key}={child}")
                    elif isinstance(child, (dict, list)):
                        found.extend(nested_identity(child))
            elif isinstance(item, list):
                for child in item:
                    found.extend(nested_identity(child))
            return found

        if isinstance(value, dict):
            local_identity = [f"{key}={item}" for key, item in value.items()
                              if key.casefold() in identity_keys and item is not None and not isinstance(item, (dict, list))]
            for key, child in value.items():
                if key.casefold() in associated_keys and isinstance(child, (dict, list)):
                    local_identity.extend(nested_identity(child))
            inherited = " ".join(part for part in (parent, " ".join(local_identity)) if part)
            for key, item in value.items():
                if item is None or isinstance(item, (str, int, float, bool)):
                    records.append(SourceLine(alias, rel, line_number, f"{inherited} {key}={item}"[:4000]))
                    line_number += 1
            for key, child in value.items():
                if isinstance(child, (dict, list)):
                    line_number = add_json_objects(child, rel, f"{inherited} {key}".strip(), line_number)
            return line_number
        if isinstance(value, list):
            for index, child in enumerate(value):
                if isinstance(child, (dict, list)):
                    line_number = add_json_objects(child, rel, f"{parent} item={index}".strip(), line_number)
                elif parent:
                    records.append(SourceLine(alias, rel, line_number, f"{parent} value={child}"))
                    line_number += 1
            return line_number
        return line_number

    for path in paths:
        try:
            rel = str(path.resolve().relative_to(root.resolve())).replace("\\", "/")
            text = path.read_text(encoding="utf-8-sig", errors="strict")
        except (OSError, UnicodeError, ValueError):
            continue
        if alias == "aizynthfinder" and path.name == "aizynthfinder.json":
            try:
                trees = json.loads(text)
            except json.JSONDecodeError:
                trees = []
            def walk_molecule(node: Any, depth: int, product_smiles: str) -> None:
                if not isinstance(node, dict):
                    return
                node_smiles = str(node.get("smiles", ""))
                if node.get("type") == "mol":
                    product_smiles = node_smiles or product_smiles
                    scores = node.get("scores")
                    if isinstance(scores, dict):
                        records.append(SourceLine(alias, rel, 0, f"target_product={product_smiles}; root scores={json.dumps(scores, ensure_ascii=False)}"))
                    for child in node.get("children", []):
                        if isinstance(child, dict) and child.get("type") == "reaction":
                            walk_molecule(child, depth + 1, product_smiles)
                elif node.get("type") == "reaction":
                    child_smiles = [str(c.get("smiles", "")) for c in node.get("children", []) if isinstance(c, dict)]
                    metadata = node.get("metadata", {})
                    stage = f"R{depth}"
                    forward = crosswalk.get("mappings", {}).get("aizynthfinder", {}).get(stage, "") or "UNVERIFIED_NO_PATENT_STEP"
                    record_text = (
                        f"{stage} {forward} target_product={product_smiles} reaction={node_smiles} "
                        f"precursors={' '.join(child_smiles)} classification={metadata.get('classification','')} "
                        f"policy_probability={metadata.get('policy_probability','')}"
                    )
                    records.append(SourceLine(alias, rel, depth, record_text))
                    for child in node.get("children", []):
                        walk_molecule(child, depth, product_smiles)
            for tree in trees if isinstance(trees, list) else []:
                walk_molecule(tree, 0, "")
            continue
        if path.suffix.lower() == ".json":
            try:
                add_json_objects(json.loads(text), rel)
                continue
            except json.JSONDecodeError:
                pass
        if path.suffix.lower() == ".jsonl":
            try:
                for number, raw in enumerate(text.splitlines(), 1):
                    if raw.strip():
                        add_json_objects(json.loads(raw), rel, line_number=number)
                continue
            except json.JSONDecodeError:
                pass
        if path.suffix.lower() in {".csv", ".tsv"}:
            delimiter = "\t" if path.suffix.lower() == ".tsv" else ","
            try:
                rows = list(csv.reader(text.splitlines(), delimiter=delimiter))
            except csv.Error:
                rows = []
            if rows:
                header = " | ".join(rows[0])
                for number, row in enumerate(rows[1:], 2):
                    records.append(SourceLine(alias, rel, number, header + " | " + " | ".join(row)))
                continue
        for number, line in enumerate(text.splitlines(), 1):
            records.append(SourceLine(alias, rel, number, line))
    return records


def normalize_number(value: str) -> Decimal | None:
    token = value.replace(",", "").replace("−", "-")
    try:
        return Decimal(token)
    except InvalidOperation:
        return None


def affirmed_context(text: str) -> str:
    text = re.sub(r"(?:yield|수율)\s*(?:은|는|이|가)?\s*(?:not|아님|아니다|아니라)", " ", text, flags=re.IGNORECASE)
    return re.sub(r"not\s+(?:a\s+)?(?:yield|수율)", " ", text, flags=re.IGNORECASE)


def units(text: str) -> set[str]:
    t = affirmed_context(text).casefold().replace("℃", "°c")
    out: set[str] = set()
    patterns = {
        "temperature": r"°\s*c|\bcelsius\b|\btemperature\b|온도|끓는점|녹는점|\bbp\b|\bmp\b|(?<=\d)\s*k\b",
        "pressure": r"\bmmhg\b|\bkpa\b|\bbar\b|\batm\b|pressure|증기압|압력",
        "time": r"\b(?:sec|seconds?|s|min|minutes?|hr|hrs|hours?)\b|(?<=\d)\s*h\b|시간|분",
        "percent": r"%|percent|percentage",
        "molar_mass": r"g\s*/\s*mol|분자량|molecular weight",
        "energy": r"(?<![a-z])(?:kcal[_/]mol|kj[_/]mol|ev)\b|energy|hof|homo|lumo|에너지",
        "distance": r"\b(?:angstrom|å|nm|pm)\b|거리",
        "token_count": r"\btokens?\b|토큰",
        "runtime": r"\b(?:sec|seconds?|s|min|minutes?|hr|hrs|hours?)\b|(?<=\d)\s*h\b|실행 시간|runtime",
    }
    for name, pattern in patterns.items():
        if re.search(pattern, t, re.IGNORECASE):
            out.add(name)
    return out


def measure_tags(text: str) -> set[str]:
    t = affirmed_context(text).casefold()
    tags = set()
    for name, pats in {
        "yield": (r"yield", r"수율"),
        "purity": (r"purity", r"순도", r"gc\s*순도"),
        "ranking_score": (r"score", r"점수", r"ranking", r"순위"),
        "temperature": (r"temperature", r"온도", r"\bbp\b", r"\bmp\b", r"끓는점", r"녹는점"),
        "mae": (r"\bmae\b",),
        "r2": (r"\br[²2]\b", r"r-squared"),
        "count": (r"\bcount\b", r"건수", r"개\b", r"반응 수", r"전구체 수", r"\b(?:entries|recommendations|rows|reactions|precursors|training|validation|held[- ]out|test)\b", r"\bsamples?_(?:train|test)\b", r"\b(?:train|test)_rows\b", r"\bn_(?:train|test)\b", r"훈련|검증|테스트"),
        "molecular_weight": (r"molecular weight", r"분자량"),
        "runtime": (r"runtime", r"실행 시간", r"걸렸", r"seconds?"),
        "tokens": (r"tokens?", r"토큰"),
        "enthalpy": (r"hof", r"enthalpy", r"형성 엔탈피"),
    }.items():
        if any(re.search(pat, t, re.IGNORECASE) for pat in pats):
            tags.add(name)
    return tags


def molecule_tags(text: str) -> set[str]:
    t = text.casefold()
    t = re.sub(r"metoprolol\s*(?:예측|prediction)\s*(?:이\s*)?(?:아닌|아님|아니다|not)", " ", t)
    found = set()
    for tag, names in MOLECULES.items():
        normalized_text = re.sub(r"[^a-z0-9]", "", t)
        matched = any(re.sub(r"[^a-z0-9]", "", name.casefold()) in normalized_text for name in names)
        if not matched:
            matched = any(smiles.casefold() in t for smiles in MOLECULE_SMILES.get(tag, ()))
        if matched:
            found.add(tag)
    return found


def stage_tags(text: str) -> set[str]:
    t = text.casefold().replace("_", " ").replace("-", " ")
    tags = {f"{m.group(1).upper()}{m.group(2)}" for m in re.finditer(r"\b([rf])\s*(\d+)\b", t, re.IGNORECASE)}
    tags.update(f"S{m.group(1)}" for m in re.finditer(r"\bstep\s*(\d+)\b", t, re.IGNORECASE))
    tags.update(f"S{m.group(1)}" for m in re.finditer(r"(\d+)\s*단계", t))
    return tags


def claim_tokens(line: str, in_code: bool) -> list[re.Match[str]]:
    if in_code or not line.strip() or line.lstrip().startswith("<!--") or re.match(r"^\s*\|?\s*:?-{3,}", line):
        return []
    # Normalize typeset powers such as 2.9 × 10−7 into a single numeric token.
    line = line.translate(str.maketrans("\u2070\u00b9\u00b2\u00b3\u2074\u2075\u2076\u2077\u2078\u2079\u207b\u207a", "0123456789-+"))
    line = re.sub(r"(\d+(?:\.\d+)?)\s*[\u00d7x]\s*10\s*(?:\^\s*)?([+-]?\d+)", r"\1e\2", line, flags=re.IGNORECASE)
    # Strip section numbering but keep any quantitative claim in the heading itself.
    line = re.sub(r"^(\s*#{1,6}\s+)\d+(?:\.\d+)*\.?\s+", r"\1", line)
    line = CITATION.sub(" ", line)
    # Structural formulas/SMILES and version/path snippets are identifiers,
    # not independently asserted measurements (their identity is checked by
    # validate_report_content.py against the chemical registry).
    line = re.sub(r"`[^`]*[A-Za-z][^`]*`", " ", line)
    line = re.sub(r"\bC\d+H\d+[A-Za-z0-9]*\b", " ", line)
    line = re.sub(r"(?<![A-Za-z])\b[RF]\d+\b", " ", line)
    line = re.sub(r"(?:출발\s*물질|반응물|전구체)\s*\d+", " ", line)
    line = re.sub(r"\b\d+-(?:chloro|chloroperoxy|bromo|fluoro|iodo)[a-z]", " ", line, flags=re.IGNORECASE)
    line = re.sub(r"\b\d+\s*-\s*\(\s*\d+[-\w]*\s*\)\s*[-\w]+", " ", line)
    line = re.sub(r"\b[23]D\b", " ", line)
    line = URL.sub(" ", line)
    line = PATENT_ID.sub(" ", line)
    line = ISO_DATETIME.sub(" ", line)
    line = HEX_ID.sub(" ", line)
    line = re.sub(r"\bSolar\s+(?:Pro|Mini)\s+4(?:\.5)?(?=\D|$)", " ", line, flags=re.IGNORECASE)
    line = re.sub(r"\bcheckpoint[- ]\d+(?:[- ]epoch[- ]\d+)?\b", " ", line, flags=re.IGNORECASE)
    line = re.sub(r"\b(?:Step|Figure|Fig\.?|Table|표|그림|Section|섹션)\s*\d+(?:\.\d+)*\b", " ", line, flags=re.IGNORECASE)
    line = NAMED_VERSION.sub(" ", line)
    line = DATE.sub(" ", line)
    line = VERSION.sub(" ", line)
    line = MARKDOWN_LINK.sub(" ", line)
    line = re.sub(r"\{width=[\d.]+\}", " ", line)
    return list(NUMBER.finditer(line))


def table_cells(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def nearby_context(text: str, token: str, occurrence: int = 0, radius: int = 90) -> str:
    wanted = normalize_number(token)
    found = [m for m in NUMBER.finditer(text) if normalize_number(m.group(0)) == wanted]
    if not found:
        return text
    match = found[min(occurrence, len(found) - 1)]
    return text[max(0, match.start() - radius):min(len(text), match.end() + radius)]


def compatible_values(claim: Decimal, source_values: list[Decimal | None], claim_context: str, source_context: str) -> bool:
    claim_text = claim_context.casefold().replace("℃", "°c")
    source_text = source_context.casefold().replace("℃", "°c")
    claim_c = bool(re.search(r"°\s*c|\bcelsius\b", claim_text))
    source_c = bool(re.search(r"°\s*c|\bcelsius\b", source_text))
    claim_k = bool(re.search(r"(?<=\d)\s*k\b", claim_text))
    source_k = bool(re.search(r"(?<=\d)\s*k\b", source_text))
    cross_temperature_units = (claim_c and source_k) or (claim_k and source_c)
    if not cross_temperature_units and any(value is not None and value == claim for value in source_values):
        return True
    if cross_temperature_units:
        for value in source_values:
            if value is None:
                continue
            converted = value - Decimal("273.15") if source_k else value + Decimal("273.15")
            places = max(0, -claim.as_tuple().exponent)
            if places <= 12:
                try:
                    if converted.quantize(Decimal(1).scaleb(-places)) == claim:
                        return True
                except InvalidOperation:
                    continue
    # A factual display may round a source value to the displayed precision,
    # but the tolerance is decimal-place rounding only, never sign removal.
    if cross_temperature_units:
        return False
    places = max(0, -claim.as_tuple().exponent)
    if places <= 12:
        for value in source_values:
            if value is None:
                continue
            try:
                if value.quantize(Decimal(1).scaleb(-places)) == claim:
                    return True
            except InvalidOperation:
                continue
    return False


def line_citations(line: str) -> list[str]:
    found: list[str] = []
    for match in CITATION.finditer(line):
        found.extend(x.strip() for x in re.split(r"[,;]", match.group(1)) if x.strip())
    return found


def source_stage_context(record: SourceLine, crosswalk: dict[str, Any]) -> set[str]:
    context = record.path + " " + record.text
    tags = stage_tags(context)
    normalized_context = context.casefold().replace("_", " ").replace("-", " ")
    alias = record.alias
    mapping = crosswalk.get("mappings", {}).get(alias, {})
    if alias == "aizynthfinder":
        for retro, forward in mapping.items():
            if retro in tags and isinstance(forward, str):
                tags.add(forward)
    elif alias in {"askcos_context_recommender", "parrot"}:
        if "S2" in tags or (alias == "parrot" and "ClCC1CO1" in context and "COCCc1ccc(O)cc1" in context):
            tags.add(str(mapping.get("Step 2", "F1")))
        if "S3" in tags or (alias == "parrot" and "CC(C)N" in context and "COCCc1ccc(OCC2CO2)cc1" in context):
            tags.add(str(mapping.get("Step 3", "F2")))
    elif alias == "patent":
        if "step2 o alkylation" in normalized_context:
            tags.add("F1")
        elif "step3 epoxide opening" in normalized_context:
            tags.add("F2")
        elif "S1" in tags:
            tags.add(str(mapping.get("Step 1", "F1")))
        elif "S2" in tags:
            tags.add(str(mapping.get("Step 2", "F2")))
    elif alias == "rdkit_reactive_site_sasa_proxy":
        if "S1" in tags:
            tags.add("F1")
        if "S2" in tags:
            tags.add("F2")
    return tags


def claim_stage_context(tags: set[str], alias: str, crosswalk: dict[str, Any]) -> set[str]:
    result = set(tags)
    mapping = crosswalk.get("mappings", {}).get(alias, {})
    if alias == "aizynthfinder":
        for retro, forward in mapping.items():
            if retro in result and isinstance(forward, str): result.add(forward)
    elif alias in {"askcos_context_recommender", "parrot"}:
        if "S2" in result: result.add(str(mapping.get("Step 2", "F1")))
        if "S3" in result: result.add(str(mapping.get("Step 3", "F2")))
    elif alias == "patent":
        if "S1" in result: result.add(str(mapping.get("Step 1", "F1")))
        if "S2" in result: result.add(str(mapping.get("Step 2", "F2")))
    return result


def verify_claim(token: str, line: str, aliases_used: list[str], alias_map: dict[str, list[Path]], records: dict[str, list[SourceLine]], root: Path, crosswalk: dict[str, Any], semantic_context: str | None = None, occurrence: int = 0, molecule_context: str | None = None, stage_context: str | None = None) -> dict[str, Any]:
    context = semantic_context or nearby_context(line, token, occurrence)
    claim_value = normalize_number(token)
    claim_units = units(context)
    claim_measures = measure_tags(context)
    if "count" in claim_measures and not re.search(r"%|percent(?:age)?", context, re.IGNORECASE):
        claim_measures.discard("yield")
    if "count" in claim_measures and not re.search(rf"{re.escape(token)}\s*(?:seconds?|secs?|minutes?|mins?|hours?|hrs?|h|s)\b", context, re.IGNORECASE):
        claim_units.difference_update({"time", "runtime"})
    claim_molecules = molecule_tags(molecule_context or context)
    claim_stages = stage_tags(stage_context or context)
    if "count" in claim_measures:
        claim_stages = set()
    candidates: list[dict[str, Any]] = []
    mismatch: list[dict[str, Any]] = []
    unknown_aliases = [a for a in aliases_used if a not in alias_map]
    if claim_value == Decimal(0) and re.search(r"0\s*(?:으로도\s*)?(?:표기되지|보고되지|포함되지)", context) and re.search(r"temperature|온도", context, re.IGNORECASE):
        for alias in aliases_used:
            if alias != "parrot":
                continue
            csv_paths = [p for p in alias_map.get(alias, []) if p.suffix.lower() == ".csv"]
            log_paths = [p for p in alias_map.get(alias, []) if p.suffix.lower() in {".md", ".log", ".txt", ".yaml", ".yml"}]
            schema_absent = False
            for path in csv_paths:
                try:
                    with path.open("r", encoding="utf-8-sig", newline="") as handle:
                        header = next(csv.reader(handle), [])
                    schema_absent = not any("temperature" in name.casefold() or "온도" in name for name in header)
                except (OSError, UnicodeError, csv.Error):
                    continue
                if schema_absent:
                    for log_path in log_paths:
                        try:
                            log_text = log_path.read_text(encoding="utf-8-sig", errors="strict")
                        except (OSError, UnicodeError):
                            continue
                        if re.search(r"use_temperature\s*:\s*false|temperature inference is disabled|온도 예측.{0,20}비활성화", log_text, re.IGNORECASE):
                            candidates.append({"alias": alias, "path": path.relative_to(root).as_posix(), "line": 1,
                                               "source_excerpt": "Parrot result schema has no temperature column and run record confirms temperature prediction disabled",
                                               "verification_method": "negated_zero_checked_against_output_schema_and_run_setting", "problems": []})
                            break
                if candidates:
                    break
    for alias in aliases_used:
        for record in records.get(alias, []):
            vals = [normalize_number(m.group(0)) for m in NUMBER.finditer(record.text)]
            if claim_value is None:
                continue
            source_context = record.path + " " + nearby_context(record.text, token)
            source_values = [normalize_number(m.group(0)) for m in NUMBER.finditer(record.text)]
            if not compatible_values(claim_value, source_values, context, source_context):
                continue
            source_units = units(source_context)
            source_measures = measure_tags(source_context)
            if "count" in claim_measures and "count" in source_measures:
                source_measures = {"count"}
            source_molecules = molecule_tags(record.path + " " + record.text)
            source_stages = source_stage_context(record, crosswalk)
            mapped_claim_stages = claim_stage_context(claim_stages, alias, crosswalk)
            problems: list[str] = []
            if claim_units and source_units and not (claim_units & source_units):
                # Unitless raw quantities may only be represented as such explicitly.
                if not re.search(r"단위\s*(?:미확인|불명|unknown)|unit\s*(?:unknown|unconfirmed|unspecified)", line, re.IGNORECASE):
                    problems.append("unit_or_dimension_mismatch")
            if claim_measures and source_measures and not (claim_measures & source_measures):
                problems.append("measure_semantics_mismatch")
            if claim_molecules:
                if not source_molecules or not (claim_molecules & source_molecules):
                    problems.append("molecule_context_mismatch")
            if claim_stages:
                if not source_stages or not (mapped_claim_stages & source_stages):
                    problems.append("reaction_stage_mismatch")
            item = {"alias": alias, "path": record.path, "line": record.line, "source_excerpt": record.text[:240], "problems": problems}
            if problems:
                mismatch.append(item)
            else:
                candidates.append(item)
    status = "verified" if candidates and not unknown_aliases else "failed"
    if unknown_aliases:
        reason = "unknown_evidence_alias"
    elif candidates:
        reason = None
    elif mismatch:
        reason = sorted({p for item in mismatch for p in item["problems"]})
    else:
        reason = "value_not_found_in_cited_sources"
    return {
        "value": token,
        "status": status,
        "reason": reason,
        "evidence_aliases": aliases_used,
        "claim_context": context[:240],
        "claim_units_or_dimensions": sorted(claim_units),
        "claim_measures": sorted(claim_measures),
        "claim_molecules": sorted(claim_molecules),
        "claim_stages": sorted(claim_stages),
        "verified_candidates": candidates[:8],
        "semantic_mismatches": mismatch[:8],
        "unknown_aliases": unknown_aliases,
    }


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8", errors="backslashreplace")
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--report", required=True, type=Path)
    ap.add_argument("--dir", required=True, type=Path, help="target evidence directory; also accepted for compatibility")
    ap.add_argument("--manifest", type=Path, default=ROOT / "skill/synthesis-report/inputs/solar_report_evidence_manifest.json")
    ap.add_argument("--stage-crosswalk", type=Path, default=Path("skill/synthesis-report/inputs/reaction_stage_crosswalk.json"))
    ap.add_argument("--project-root", type=Path, default=ROOT)
    ap.add_argument("--audit-json", type=Path, help="write detailed claim-by-claim audit JSON")
    args = ap.parse_args()

    project_root = args.project_root.resolve()
    report_path = args.report if args.report.is_absolute() else project_root / args.report
    evidence_dir = args.dir if args.dir.is_absolute() else project_root / args.dir
    manifest_path = args.manifest if args.manifest.is_absolute() else project_root / args.manifest
    if not report_path.is_file():
        ap.error(f"report file does not exist: {report_path}")
    if not evidence_dir.is_dir():
        ap.error(f"evidence directory does not exist: {evidence_dir}")
    try:
        text = report_path.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeError) as exc:
        ap.error(f"report must be readable UTF-8: {exc}")

    alias_map, manifest_errors = build_aliases(project_root, manifest_path, evidence_dir)
    crosswalk_value = str(args.stage_crosswalk)
    crosswalk_path = args.stage_crosswalk.resolve() if args.stage_crosswalk.is_absolute() else safe_project_path(project_root, crosswalk_value)
    if crosswalk_path:
        try:
            crosswalk_path.relative_to(project_root)
        except ValueError:
            crosswalk_path = None
    try:
        crosswalk = json.loads(crosswalk_path.read_text(encoding="utf-8-sig")) if crosswalk_path and crosswalk_path.is_file() else {}
    except (OSError, UnicodeError, json.JSONDecodeError):
        crosswalk = {}
        manifest_errors.append("reaction_stage_crosswalk_unreadable")
    if not crosswalk:
        manifest_errors.append("reaction_stage_crosswalk_missing")
    elif crosswalk_path:
        alias_map["stage_crosswalk"] = [crosswalk_path]
    records = {alias: source_records(alias, paths, project_root, crosswalk) for alias, paths in alias_map.items()}
    claims: list[dict[str, Any]] = []
    in_code = False
    excluded_lines = 0
    table_header: list[str] | None = None
    for line_no, raw in enumerate(text.splitlines(), 1):
        if FENCE.match(raw):
            in_code = not in_code
            excluded_lines += 1
            continue
        stripped = raw.strip()
        if not in_code and stripped.startswith("|"):
            cells = table_cells(raw)
            separator = bool(cells) and all(re.fullmatch(r":?-{3,}:?", c) for c in cells)
            next_is_separator = False
            if table_header is None and line_no < len(text.splitlines()):
                following = text.splitlines()[line_no].strip()
                if following.startswith("|"):
                    next_cells = table_cells(following)
                    next_is_separator = bool(next_cells) and all(re.fullmatch(r":?-{3,}:?", c) for c in next_cells)
            if separator:
                excluded_lines += 1
                continue
            if table_header is None and next_is_separator:
                table_header = cells
                excluded_lines += 1
                continue
            width = len(table_header or cells)
            if width and len(cells) > width:
                cells = cells[:width - 1] + [" | ".join(cells[width - 1:])]
            elif width and len(cells) < width:
                cells += [""] * (width - len(cells))
            aliases_used = line_citations(raw)
            row_context = " ".join(cells)
            for index, cell in enumerate(cells):
                header = table_header[index] if table_header and index < len(table_header) else ""
                cleaned = re.sub(r"〔\s*근거\s*:[^〕]+〕", " ", cell, flags=re.IGNORECASE)
                tokens = claim_tokens(cleaned, False)
                for match in tokens:
                    token = match.group(0)
                    cell_occurrence = sum(1 for prior in tokens[:tokens.index(match)] if normalize_number(prior.group(0)) == normalize_number(token))
                    context = f"{header} {cleaned}"
                    if aliases_used:
                        claim = verify_claim(token, raw, aliases_used, alias_map, records, project_root, crosswalk, context, cell_occurrence, row_context, row_context)
                        claim.update({"line": line_no, "excerpt": raw.strip()[:260]})
                        claims.append(claim)
                    else:
                        claims.append({"line": line_no, "excerpt": raw.strip()[:260], "value": token, "status": "failed", "reason": "missing_evidence_citation"})
            continue
        if not stripped.startswith("|"):
            table_header = None
        tokens = claim_tokens(raw, in_code)
        if not tokens:
            if NUMBER.search(raw):
                excluded_lines += 1
            continue
        aliases_used = line_citations(raw)
        if not aliases_used:
            for match in tokens:
                claims.append({"line": line_no, "excerpt": raw.strip()[:260], "value": match.group(0), "status": "failed", "reason": "missing_evidence_citation"})
            continue
        token_occurrences: dict[str, int] = {}
        for match in tokens:
            token = match.group(0)
            normalized = str(normalize_number(token))
            occurrence = token_occurrences.get(normalized, 0)
            token_occurrences[normalized] = occurrence + 1
            claim = verify_claim(token, raw, aliases_used, alias_map, records, project_root, crosswalk, occurrence=occurrence)
            claim.update({"line": line_no, "excerpt": raw.strip()[:260]})
            claims.append(claim)

    failed = [c for c in claims if c.get("status") != "verified"]
    result = {
        "status": "passed" if not failed and not manifest_errors else "failed",
        "report": str(report_path),
        "manifest": str(manifest_path),
        "evidence_alias_count": len(alias_map),
        "evidence_file_count": len({p for paths in alias_map.values() for p in paths}),
        "numeric_claim_count": len(claims),
        "verified_claim_count": len(claims) - len(failed),
        "failed_claim_count": len(failed),
        "excluded_procedural_or_metadata_lines": excluded_lines,
        "manifest_errors": manifest_errors,
        "claims": claims,
        "policy": "A claim passes only when its numeric value is found in explicitly cited manifest sources and detectable measure/unit/molecule/stage context is compatible. Missing, ambiguous, or mismatched evidence fails closed.",
    }
    payload = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if args.audit_json:
        out = args.audit_json if args.audit_json.is_absolute() else project_root / args.audit_json
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(payload, encoding="utf-8", newline="\n")
    print(json.dumps({k: v for k, v in result.items() if k != "claims"}, ensure_ascii=False, indent=2))
    for claim in failed[:100]:
        print(f"line {claim['line']} value={claim['value']} reason={claim.get('reason')} excerpt={claim.get('excerpt','')}")
    if len(failed) > 100:
        print(f"... {len(failed)-100} additional failed claims; see audit JSON")
    return 0 if result["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
