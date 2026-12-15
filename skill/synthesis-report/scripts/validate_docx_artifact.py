#!/usr/bin/env python3
"""Check that a generated DOCX is readable and contains expected figures/tables."""
import argparse
import json
from pathlib import Path

from docx import Document

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("docx", type=Path)
    parser.add_argument("--min-images", type=int, default=0)
    parser.add_argument("--min-tables", type=int, default=0)
    args = parser.parse_args()
    doc = Document(args.docx)
    result = {
        "status": "success" if len(doc.inline_shapes) >= args.min_images and len(doc.tables) >= args.min_tables else "failed",
        "docx": str(args.docx),
        "paragraphs": len(doc.paragraphs),
        "tables": len(doc.tables),
        "images": len(doc.inline_shapes),
        "page_count": None,
        "page_count_note": "DOCX object model does not provide rendered page count; verify after PDF rendering.",
    }
    print(json.dumps(result, ensure_ascii=False))
    return 0 if result["status"] == "success" else 1

if __name__ == "__main__":
    raise SystemExit(main())
