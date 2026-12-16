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
    (fixture / "evidence_index.json").write_text(json.dumps({"evidence": {"fixture": {"files": ["evidence/fixture.json"]}}}), encoding="utf-8")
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
        "Epichlorohydrin R3 is an unverified model hypothesis with no patent step.\n"
        "| Material | SMILES | Evidence |\n|---|---|---|\n"
        "| Metoprolol | COCCc1ccc(OCC(O)CNC(C)C)cc1 | yield 12.34 percentage points, R1 〔근거: fixture〕 |\n"
        "![fixture](fixture.png)\n"
        "```powershell\npython run.py --input input.json\n```\n",
        encoding="utf-8",
    )
    good_result = call([
        sys.executable, str(SCRIPTS / "check_numbers.py"), "--report", str(good), "--dir", str(evidence),
        "--manifest", str(evidence_manifest), "--project-root", str(fixture), "--stage-crosswalk", str(stage_crosswalk),
    ])
    assert good_result.returncode == 0, (good_result.stdout, good_result.stderr)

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
    assert submission_hash_before == hashlib.sha256(submission_markdown.read_bytes()).hexdigest()
    print(json.dumps({"status": "pass", "checks": 6, "fixture_only": True, "submission_report_modified": False,
                      "fixture_root": str(fixture.relative_to(ROOT)), "pdf_pages": 1}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
