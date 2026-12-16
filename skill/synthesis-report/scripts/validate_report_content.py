#!/usr/bin/env python3
"""Fail-closed static preflight for identity, routes, provenance and report freshness."""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


def safe_project_file(root: Path, value: str) -> Path | None:
    candidate = Path(value)
    if candidate.is_absolute() or ".." in candidate.parts:
        return None
    result = (root / candidate).resolve()
    try:
        result.relative_to(root.resolve())
    except ValueError:
        return None
    return result


def load_json(path: Path, errors: list[dict[str, str]], label: str) -> dict:
    try:
        value = json.loads(path.read_text(encoding="utf-8-sig"))
        if not isinstance(value, dict):
            raise ValueError("top-level JSON must be an object")
        return value
    except (OSError, UnicodeError, json.JSONDecodeError, ValueError) as exc:
        errors.append({"check": label, "error": "unreadable_or_invalid", "detail": str(exc)})
        return {}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report", required=True, type=Path)
    parser.add_argument("--project-root", type=Path, default=ROOT)
    parser.add_argument("--model-manifest", type=Path, default=Path("results/metoprolol/model_versions.json"))
    parser.add_argument("--identity-registry", type=Path, default=Path("skill/synthesis-report/inputs/chemical_identity_registry.json"))
    parser.add_argument("--report-manifest", type=Path, default=Path("skill/synthesis-report/inputs/solar_report_evidence_manifest.json"))
    parser.add_argument("--stage-crosswalk", type=Path, default=Path("skill/synthesis-report/inputs/reaction_stage_crosswalk.json"))
    parser.add_argument("--output-json", type=Path)
    args = parser.parse_args()
    root = args.project_root.resolve()
    report_path = args.report if args.report.is_absolute() else root / args.report
    if not report_path.is_file():
        parser.error(f"report does not exist: {report_path}")
    try:
        report = report_path.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeError) as exc:
        parser.error(f"report is not readable UTF-8: {exc}")

    errors: list[dict[str, str]] = []
    paths = {
        "model": safe_project_file(root, str(args.model_manifest)),
        "identity": safe_project_file(root, str(args.identity_registry)),
        "manifest": safe_project_file(root, str(args.report_manifest)),
        "crosswalk": safe_project_file(root, str(args.stage_crosswalk)),
    }
    data: dict[str, dict] = {}
    for key, path in paths.items():
        if path is None:
            errors.append({"check": key, "error": "unsafe_path"})
            data[key] = {}
        else:
            data[key] = load_json(path, errors, key)

    # Require every registered material to appear with its exact expected SMILES on one table row.
    table_rows = [line.casefold() for line in report.splitlines() if "|" in line]
    identities = data["identity"].get("identities", [])
    for item in identities:
        if not item.get("required_in_identity_table", False):
            continue
        name, smiles = item.get("display_name", "").casefold(), item.get("smiles", "").casefold()
        if not name or not smiles or not any(name in row and smiles in row for row in table_rows):
            errors.append({"check": "chemical_identity", "error": "name_and_smiles_not_paired_in_table", "identity": str(item.get("id", "unknown"))})
        for forbidden in item.get("forbidden_names", []):
            if forbidden.casefold() in report.casefold():
                errors.append({"check": "chemical_identity", "error": "known_incorrect_name_present", "identity": str(item.get("id", "unknown")), "term": forbidden})

    # Every one of the six official source records must be present, including exact revision identifiers.
    models = data["model"].get("models", {})
    for model_id, model in models.items():
        for field in ("official_url", "branch", "commit"):
            value = model.get(field)
            if not value or str(value) not in report:
                errors.append({"check": "model_source_identity", "error": f"missing_{field}", "model": model_id})
        version = model.get("package_version") or model.get("model_version")
        if version and str(version) not in report:
            errors.append({"check": "model_source_identity", "error": "missing_declared_version", "model": model_id})

    # Direction and mapping labels are explicit and machine-checked against the project crosswalk.
    crosswalk = data["crosswalk"].get("mappings", {})
    lower = report.casefold()
    if not re.search(r"\bR1\b", report) or not re.search(r"\bF1\b", report):
        errors.append({"check": "route_numbering", "error": "retro_or_forward_labels_missing"})
    has_retro = any(term in lower for term in ("retrosynthesis", "\uC5ED\uD569\uC131"))
    has_forward = any(term in lower for term in ("forward synthesis", "\uC21C\uBC29\uD5A5 \uD569\uC131", "\uC21C\uBC29\uD5A5\uD569\uC131"))
    if not (has_retro and has_forward) or not ("R1" in report and "F1" in report):
        errors.append({"check": "route_numbering", "error": "retro_forward_direction_separation_missing"})
    required_mappings = (("R1", "F2", "aizynthfinder"), ("R2", "F1", "aizynthfinder"), ("Step 2", "F1", "askcos_context_recommender"), ("Step 3", "F2", "askcos_context_recommender"))
    for source, target, _model in required_mappings:
        if not re.search(re.escape(source) + r"[^\n]{0,160}" + re.escape(target) + r"|" + re.escape(target) + r"[^\n]{0,160}" + re.escape(source), report, re.IGNORECASE):
            errors.append({"check": "route_numbering", "error": "explicit_stage_crosswalk_missing", "mapping": f"{source}_to_{target}"})
    if crosswalk.get("aizynthfinder", {}).get("R1") != "F2" or crosswalk.get("aizynthfinder", {}).get("R2") != "F1" or crosswalk.get("aizynthfinder", {}).get("R3") is not None:
        errors.append({"check": "reaction_stage_crosswalk", "error": "unexpected_aizynth_to_patent_mapping"})

    branch = data["crosswalk"].get("unverified_branch", {})
    if branch:
        product = str(branch.get("product", "epichlorohydrin"))
        if product.casefold() in lower and not any(term in lower for term in ("unverified", "unvalidated", "hypothesis", "\uAC80\uC99D\uB418\uC9C0 \uC54A", "\uBBF8\uAC80\uC99D")):
            errors.append({"check": "unverified_precursor_route", "error": "epichlorohydrin_branch_not_marked_unverified"})
        if product.casefold() in lower and ("R3" not in report or not any(term in lower for term in ("no patent step", "no corresponding patent step", "\uD2B9\uD5C8 \uB2E8\uACC4 \uC5C6", "\uD2B9\uD5C8 \uC5F0\uACB0 \uB2E8\uACC4 \uC5C6"))):
            errors.append({"check": "unverified_precursor_route", "error": "R3_not_separated_from_patent_forward_route"})

    # Current artifact state supersedes stale preflight statements copied into the report.
    expected = data["manifest"].get("expected_outputs", [])
    outputs_present = bool(expected) and all((safe_project_file(root, value) or Path("/__unsafe__")).is_file() for value in expected)
    stale_terms = (
        "\uCD5C\uC885 \uBCF4\uACE0\uC11C\uAC00 \uC544\uC9C1 \uC0DD\uC131\uB418\uC9C0 \uC54A",
        "\uCD5C\uC885 pdf\uAC00 \uC544\uC9C1 \uB80C\uB354\uB9C1\uB418\uC9C0 \uC54A",
        "\uC2E4\uC81C \uCD5C\uC885 \uBCF4\uACE0\uC11C pdf\uB294 \uC544\uC9C1 \uB80C\uB354\uB9C1\uB418\uC9C0 \uC54A\uC558\uB2E4",
        "\uC774 \uC791\uC5C5\uC5D0\uC11C\uB294 \uCD94\uB860 \uD638\uCD9C \uBBF8\uC218\uD589",
        "final report not yet generated", "final pdf not yet rendered", "report has not yet been generated",
    )
    if outputs_present:
        for term in stale_terms:
            if term.casefold() in lower:
                errors.append({"check": "current_status", "error": "stale_report_generation_status_present", "phrase": term})
    opencode = data["model"].get("additional_analyses", {}).get("opencode", {})
    if str(opencode.get("model_execution", "")).startswith("success") and re.search(r"OpenCode.{0,160}(?:inference was not run|no inference call|\uCD94\uB860 \uD638\uCD9C \uBBF8\uC218\uD589|\uCD94\uB860\uD638\uCD9C \uBBF8\uC218\uD589|\uCD94\uB860 \uD638\uCD9C\uC744? \uC218\uD589\uD558\uC9C0 \uC54A)", report, re.IGNORECASE | re.DOTALL):
        errors.append({"check": "current_status", "error": "report_contradicts_recorded_opencode_execution"})

    fences = re.findall(r"^\s*(```|~~~)", report, re.MULTILINE)
    if len(fences) % 2:
        errors.append({"check": "reproduction_format", "error": "unbalanced_code_fence"})
    in_code = False
    for number, line in enumerate(report.splitlines(), 1):
        if re.match(r"^\s*(```|~~~)", line):
            in_code = not in_code
        elif in_code and line.strip():
            if re.search(r";\s*(?:python|py|\.venv|uv|docker|wsl)\b|\s&&\s|\s\|\|\s", line, re.IGNORECASE):
                errors.append({"check": "reproduction_format", "error": "multiple_commands_on_one_line", "line": str(number)})
            if len(line) > 160 and re.match(r"^\s*(?:python|\.venv|py\s|uv\s|docker\s|wsl\s)", line, re.IGNORECASE):
                errors.append({"check": "reproduction_format", "error": "command_line_too_long", "line": str(number)})

    hangul = len(re.findall(r"[\uAC00-\uD7A3]", report))
    if hangul < 200:
        errors.append({"check": "report_language", "error": "insufficient_korean_text"})
    result = {
        "status": "passed" if not errors else "failed", "report": str(report_path),
        "model_count": len(models), "identity_count": len(identities),
        "crosswalk_mapping_count": sum(len(value) for value in crosswalk.values() if isinstance(value, dict)),
        "expected_outputs_present": outputs_present, "hangul_character_count": hangul, "errors": errors,
        "interpretation": "Static content checks only; chemical meaning and source authority still require review.",
    }
    payload = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if args.output_json:
        output = args.output_json if args.output_json.is_absolute() else root / args.output_json
        try:
            output.resolve().relative_to(root)
        except ValueError:
            parser.error("--output-json must remain inside --project-root")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(payload, encoding="utf-8", newline="\n")
    print(payload, end="")
    return 0 if result["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
