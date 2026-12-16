#!/usr/bin/env python3
"""Locally verify critical final-report Skill requirements without model calls."""
from __future__ import annotations

import argparse
import json
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skill", type=Path, default=Path("skill/synthesis-report/SKILL.md"))
    parser.add_argument("--output", type=Path, default=Path("logs/skill_requirement_audit_2026-12-16.json"))
    args = parser.parse_args()
    skill_path = args.skill
    text = skill_path.read_text(encoding="utf-8")
    lower = text.lower()
    checks = {
        "metoprolol_target_and_smiles_required": "metoprolol" in lower and "smiles" in lower,
        "solar_pro4_authors_final_report": "solar pro 4" in lower and "final" in lower and "report" in lower,
        "explicit_recommended_model_id": "upstage/solar-pro4" in lower,
        "explicit_max_reasoning_variant": "--variant max" in lower,
        "synthx_simulated_demo_distinguished_from_live": "official offline demo is simulated" in lower and "not live target inference" in lower,
        "model_ranks_are_not_yields": ("search scores" in lower or "rank scores" in lower) and "not yields" in lower,
        "patent_experimental_values_separated": "patent experimental" in lower and "not model predictions" in lower,
        "epi_values_labeled_estimates": "epi suite values are estimates" in lower or "EPI Suite values are estimates" in text,
        "report_covers_route_conditions_yield_and_limits": all(term in lower for term in ("route", "conditions", "yield", "limitations")),
        "edge_pdf_renderer_command_present": "md_to_edge_pdf.py" in text,
        "twenty_page_validator_command_present": "--max-pages 20 --require-visuals" in text,
        "report_input_manifest_preflight_present": "solar_report_evidence_manifest.json" in text and "validate_report_inputs.py" in text,
        "final_report_not_manually_edited": "manually edit final prose" in lower or "do not manually edit final prose" in lower,
    }
    result = {
        "skill_path": skill_path.as_posix(),
        "status": "pass" if all(checks.values()) else "review_required",
        "passed": sum(checks.values()),
        "total": len(checks),
        "checks": checks,
        "recommended_execution": {
            "model_id": "upstage/solar-pro4",
            "reasoning_variant": "max",
            "command_template_present": "--model upstage/solar-pro4 --variant max" in text,
        },
        "api_calls_made": 0,
    }
    output = args.output
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2, ensure_ascii=True) + "\n", encoding="ascii")
    print(json.dumps(result, indent=2, ensure_ascii=True))
    return 0 if result["status"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
