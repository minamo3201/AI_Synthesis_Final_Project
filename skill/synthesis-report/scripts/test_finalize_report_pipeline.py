#!/usr/bin/env python3
"""Local-only fixture checks for report finalization; never creates submission outputs."""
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
    return (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", struct.pack(">IIBBBBB", 1, 1, 8, 2, 0, 0, 0))
        + chunk(b"IDAT", zlib.compress(b"\x00\x22\x88\xaa"))
        + chunk(b"IEND", b"")
    )


def call(args: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(args, cwd=ROOT, text=True, encoding="utf-8", errors="replace", capture_output=True, check=False)


def main() -> int:
    base = ROOT / ".cache"
    base.mkdir(exist_ok=True)
    fixture = base / f"report-pipeline-fixture-{os.getpid()}"
    fixture.mkdir()
    evidence = fixture / "evidence"
    evidence.mkdir()

    # 1. Native CLI must require both positional evidence arguments (argparse exit 2).
    missing_args = call([sys.executable, str(SCRIPTS / "check_numbers.py")])
    assert missing_args.returncode == 2, (missing_args.returncode, missing_args.stderr)
    assert "--report" in missing_args.stderr and "--dir" in missing_args.stderr

    # 2. Missing/empty Markdown must stop before checking, conversion, or file creation.
    absent = fixture / "absent.md"
    absent_docx, absent_pdf = fixture / "must-not-exist.docx", fixture / "must-not-exist.pdf"
    blocked = call([
        sys.executable, str(SCRIPTS / "finalize_report.py"),
        "--report", str(absent), "--dir", str(evidence),
        "--docx", str(absent_docx), "--pdf", str(absent_pdf),
    ])
    assert blocked.returncode == 2, (blocked.returncode, blocked.stdout, blocked.stderr)
    assert "solar_markdown_missing" in blocked.stdout
    assert "[check_numbers]" not in blocked.stdout
    assert not absent_docx.exists() and not absent_pdf.exists()

    # 3. Synthetic, explicitly labeled fixture exercises every downstream stage.
    (evidence / "fixture.json").write_text(json.dumps({"synthetic_fixture_value": 12.34}), encoding="utf-8")
    (fixture / "fixture.png").write_bytes(png_1x1())
    markdown = fixture / "fixture_report_NOT_SUBMISSION.md"
    markdown.write_text(
        "# Pipeline Fixture — NOT A SUBMISSION\n\n"
        "Synthetic values for local script-order verification only.\n\n"
        "| Item | Value |\n|---|---:|\n| Fixture datum | 12.34 |\n\n"
        "![Synthetic one-pixel fixture](fixture.png){width=2}\n",
        encoding="utf-8",
        newline="\n",
    )
    docx, pdf = fixture / "fixture_output.docx", fixture / "fixture_output.pdf"
    submission_markdown = ROOT / "report/metoprolol_final.md"
    submission_existed_before = submission_markdown.exists()
    completed = call([
        sys.executable, str(SCRIPTS / "finalize_report.py"),
        "--report", str(markdown), "--dir", str(evidence),
        "--docx", str(docx), "--pdf", str(pdf),
        "--max-pages", "20", "--edge-timeout", "120", "--settle-timeout", "15",
    ])
    assert completed.returncode == 0, (completed.returncode, completed.stdout, completed.stderr)
    assert docx.is_file() and pdf.is_file()
    assert "[check_numbers] exit=0" in completed.stdout
    assert "[markdown_to_docx] exit=0" in completed.stdout
    assert "[markdown_to_edge_pdf] exit=0" in completed.stdout
    assert "[validate_report_package] exit=0" in completed.stdout
    assert '"status": "success"' in completed.stdout
    assert '"pdf_pages": 1' in completed.stdout
    assert submission_markdown.exists() is submission_existed_before

    print(json.dumps({
        "status": "pass",
        "tests": 3,
        "fixture_root": str(fixture.relative_to(ROOT)),
        "fixture_only": True,
        "submission_report_created": False,
        "docx_bytes": docx.stat().st_size,
        "pdf_bytes": pdf.stat().st_size,
        "pdf_pages": 1,
    }, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
