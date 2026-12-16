#!/usr/bin/env python3
"""Query the public EPI Suite Web beta MPBPWIN endpoint for a CSV of compounds.

Input CSV columns: name,role,smiles. Saves immutable JSON responses and a
comparison CSV with estimate and any service-supplied experimental values.
This validates transport/schema only; it does not validate scientific accuracy.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

ENDPOINT = "https://episuite.dev/api/submit"


def selected(obj: dict, key: str) -> tuple[str, str]:
    block = obj.get(key) or {}
    value = block.get("selectedValue") or block.get("estimatedValue") or {}
    return (str(value.get("value", "")), str(value.get("units", "")))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--input", required=True, type=Path)
    ap.add_argument("--output-dir", required=True, type=Path)
    ap.add_argument("--timeout", type=float, default=60)
    ap.add_argument("--retries", type=int, default=2)
    args = ap.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    rows: list[dict] = []
    with args.input.open(newline="", encoding="utf-8-sig") as stream:
        compounds = list(csv.DictReader(stream))
    required = {"name", "role", "smiles"}
    if not compounds or not required.issubset(compounds[0]):
        ap.error("input CSV must have name,role,smiles columns and at least one row")

    for compound in compounds:
        name = compound["name"].strip()
        role = compound["role"].strip()
        smiles = compound["smiles"].strip()
        slug = "".join(c.lower() if c.isalnum() else "_" for c in name).strip("_")
        query = urlencode({"smiles": smiles, "modules": "physicalProperties", "chemicalName": name})
        request = Request(f"{ENDPOINT}?{query}", headers={"User-Agent": "AI-Synthesis-Final-Project/1.0"})
        response_bytes = b""
        response_headers: dict[str, str] = {}
        status: int | None = None
        error: str | None = None
        for attempt in range(args.retries + 1):
            try:
                with urlopen(request, timeout=args.timeout) as response:
                    status = response.status
                    response_headers = {k.lower(): v for k, v in response.headers.items()}
                    response_bytes = response.read()
                break
            except (HTTPError, URLError, TimeoutError, OSError) as exc:
                error = f"{type(exc).__name__}: {exc}"
                if attempt < args.retries:
                    time.sleep(min(2 ** attempt, 8))
        prefix = args.output_dir / slug
        (prefix.with_suffix(".headers.json")).write_text(
            json.dumps(response_headers, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )
        digest = hashlib.sha256(response_bytes).hexdigest() if response_bytes else None
        raw_path = prefix.with_suffix(".raw.json")
        parsed: dict = {}
        if response_bytes:
            raw_path.write_bytes(response_bytes)
            try:
                parsed = json.loads(response_bytes)
            except json.JSONDecodeError as exc:
                error = f"JSONDecodeError: {exc}"
        meta = {
            **compound,
            "endpoint": ENDPOINT,
            "requested_at_utc": datetime.now(timezone.utc).isoformat(),
            "http_status": status,
            "response_bytes": len(response_bytes),
            "response_sha256": digest,
            "raw_response": str(raw_path) if response_bytes else None,
            "error": error,
            "value_semantics": "EPI Suite estimated screening outputs; experimentalValues reported separately if available",
        }
        if parsed:
            for key, out_name in (("meltingPoint", "melting_point"), ("boilingPoint", "boiling_point"), ("vaporPressure", "vapor_pressure")):
                block = parsed.get(key) or {}
                value, units = selected(parsed, key)
                meta[f"{out_name}_selected"] = value
                meta[f"{out_name}_units"] = units
                meta[f"{out_name}_value_type"] = (block.get("selectedValue") or block.get("estimatedValue") or {}).get("valueType")
                meta[f"{out_name}_experimental_values"] = block.get("experimentalValues", [])
        (prefix.with_suffix(".metadata.json")).write_text(
            json.dumps(meta, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )
        rows.append(meta)
        print(json.dumps({k: meta.get(k) for k in ("name", "http_status", "melting_point_selected", "melting_point_units", "boiling_point_selected", "boiling_point_units", "error")}, ensure_ascii=False))

    fields = ["name", "role", "smiles", "http_status", "melting_point_selected", "melting_point_units", "melting_point_value_type", "melting_point_experimental_values", "boiling_point_selected", "boiling_point_units", "boiling_point_value_type", "boiling_point_experimental_values", "response_sha256", "error"]
    with (args.output_dir / "comparison.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            flattened = dict(row)
            for key in ("melting_point_experimental_values", "boiling_point_experimental_values"):
                flattened[key] = json.dumps(row.get(key, []), ensure_ascii=False)
            writer.writerow(flattened)
    return 0 if all(row.get("http_status") == 200 and not row.get("error") for row in rows) else 1


if __name__ == "__main__":
    raise SystemExit(main())
