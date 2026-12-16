#!/usr/bin/env python3
"""Validate and package an already Solar-authored Markdown report.

This script never writes or edits report prose. It refuses to run downstream
checks when the Markdown is absent/empty, then performs numeric presence check,
DOCX conversion, Edge PDF rendering, and final package/page-count validation.
Run it from any directory; project paths are resolved from this file's root.
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SCRIPTS = ROOT / "skill/synthesis-report/scripts"


def project_path(value: str | Path) -> Path:
    path = Path(value)
    resolved = (ROOT / path).resolve() if not path.is_absolute() else path.resolve()
    try:
        resolved.relative_to(ROOT)
    except ValueError as exc:
        raise ValueError(f"path must remain inside project root: {value}") from exc
    return resolved


def run_step(label: str, command: list[str]) -> subprocess.CompletedProcess[str]:
    print(f"[{label}] {' '.join(command)}", flush=True)
    child_env = os.environ.copy()
    child_env["PYTHONIOENCODING"] = "utf-8"
    result = subprocess.run(
        command,
        cwd=ROOT,
        text=True,
        encoding="utf-8",
        errors="replace",
        env=child_env,
        capture_output=True,
        check=False,
    )
    if result.stdout:
        print(result.stdout.rstrip().encode("ascii", "backslashreplace").decode("ascii"))
    if result.stderr:
        print(result.stderr.rstrip().encode("ascii", "backslashreplace").decode("ascii"), file=sys.stderr)
    print(f"[{label}] exit={result.returncode}", flush=True)
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report", type=Path, default=Path("report/metoprolol_final.md"))
    parser.add_argument("--dir", dest="evidence_dir", type=Path, default=Path("results/metoprolol"))
    parser.add_argument("--docx", type=Path, default=Path("report/metoprolol_final.docx"))
    parser.add_argument("--pdf", type=Path, default=Path("report/metoprolol_final.pdf"))
    parser.add_argument("--max-pages", type=int, default=20)
    parser.add_argument("--edge-timeout", type=int, default=120)
    parser.add_argument("--settle-timeout", type=int, default=15)
    parser.add_argument("--overwrite-derived", action="store_true", help="allow replacing existing DOCX/PDF outputs; never replaces Markdown")
    args = parser.parse_args()

    try:
        report = project_path(args.report)
        evidence_dir = project_path(args.evidence_dir)
        docx = project_path(args.docx)
        pdf = project_path(args.pdf)
    except ValueError as exc:
        parser.error(str(exc))

    # Gate the entire downstream pipeline before invoking any checker or converter.
    if not report.is_file():
        print(json.dumps({"status": "blocked", "reason": "solar_markdown_missing", "report": str(report)}, ensure_ascii=False))
        return 2
    try:
        markdown = report.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeError) as exc:
        print(json.dumps({"status": "blocked", "reason": "solar_markdown_unreadable", "detail": str(exc)}, ensure_ascii=False))
        return 2
    if not markdown.strip():
        print(json.dumps({"status": "blocked", "reason": "solar_markdown_empty", "report": str(report)}, ensure_ascii=False))
        return 2
    if not evidence_dir.is_dir():
        print(json.dumps({"status": "blocked", "reason": "evidence_directory_missing", "evidence_dir": str(evidence_dir)}, ensure_ascii=False))
        return 2
    if docx == report or pdf == report or docx == pdf:
        parser.error("report, DOCX, and PDF paths must be distinct")
    existing = [str(path) for path in (docx, pdf) if path.exists()]
    if existing and not args.overwrite_derived:
        print(json.dumps({"status": "blocked", "reason": "derived_output_exists", "paths": existing}, ensure_ascii=False))
        return 2

    # 1) Numeric presence checker: both mandatory flags are always supplied.
    result = run_step("check_numbers", [
        sys.executable, str(SCRIPTS / "check_numbers.py"),
        "--report", str(report), "--dir", str(evidence_dir),
    ])
    if result.returncode:
        return result.returncode

    # 2) DOCX conversion (positional Markdown, output arguments).
    result = run_step("markdown_to_docx", [
        sys.executable, str(SCRIPTS / "md_to_docx.py"), str(report), str(docx),
    ])
    if result.returncode:
        return result.returncode
    if not docx.is_file() or docx.stat().st_size == 0:
        print(json.dumps({"status": "failed", "reason": "docx_missing_or_empty", "docx": str(docx)}, ensure_ascii=False))
        return 1

    # 3) PDF is rendered from the exact same Markdown source, not from edited DOCX prose.
    result = run_step("markdown_to_edge_pdf", [
        sys.executable, str(SCRIPTS / "md_to_edge_pdf.py"), str(report), str(pdf),
        "--timeout", str(args.edge_timeout), "--settle-timeout", str(args.settle_timeout),
    ])
    if result.returncode:
        return result.returncode
    if not pdf.is_file() or pdf.stat().st_size == 0:
        print(json.dumps({"status": "failed", "reason": "pdf_missing_or_empty", "pdf": str(pdf)}, ensure_ascii=False))
        return 1

    # 4) Validate DOCX structure and the actual rendered PDF page count.
    result = run_step("validate_report_package", [
        sys.executable, str(SCRIPTS / "validate_report_package.py"),
        "--docx", str(docx), "--pdf", str(pdf),
        "--max-pages", str(args.max_pages), "--require-visuals",
    ])
    if result.returncode:
        return result.returncode
    try:
        validation = json.loads(result.stdout)
    except json.JSONDecodeError:
        print(json.dumps({"status": "failed", "reason": "validator_output_not_json"}, ensure_ascii=False))
        return 1
    page_count = validation.get("pdf", {}).get("pages")
    passed = validation.get("passed") is True and isinstance(page_count, int) and page_count <= args.max_pages
    final = {
        "status": "success" if passed else "failed",
        "report": str(report.relative_to(ROOT)),
        "docx": str(docx.relative_to(ROOT)),
        "pdf": str(pdf.relative_to(ROOT)),
        "pdf_pages": page_count,
        "max_pages": args.max_pages,
        "solar_authored_markdown_modified": False,
        "validation": validation,
    }
    print(json.dumps(final, ensure_ascii=False, indent=2))
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
