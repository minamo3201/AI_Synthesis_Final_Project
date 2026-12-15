#!/usr/bin/env python
"""Summarize actual AiZynthFinder candidate screen outputs without editing raw results."""
import argparse
import csv
import json
from pathlib import Path

from rdkit import Chem
from rdkit.Chem import rdMolDescriptors


def walk(node):
    yield node
    for child in node.get("children", []):
        yield from walk(child)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--project-root", type=Path, default=Path(__file__).resolve().parents[3])
    args = parser.parse_args()
    root = args.project_root.resolve()
    base = root / "results" / "candidate_screening"
    inputs = json.loads((base / "input.json").read_text(encoding="utf-8"))
    rows = []
    for candidate in inputs["candidates"]:
        slug = candidate["id"]
        result_path = base / slug / "aizynthfinder.json"
        status_path = base / slug / "aizynthfinder_status.json"
        summary_path = base / slug / "aizynthfinder_summary.json"
        status = json.loads(status_path.read_text(encoding="utf-8"))
        summary = json.loads(summary_path.read_text(encoding="utf-8"))
        routes = json.loads(result_path.read_text(encoding="utf-8"))
        mol = Chem.MolFromSmiles(candidate["smiles"])
        if mol is None:
            raise ValueError(f"Invalid input SMILES: {slug}")
        canonical = Chem.MolToSmiles(mol, canonical=True, isomericSmiles=True)
        if canonical != Chem.MolToSmiles(Chem.MolFromSmiles(summary["input_smiles"]), canonical=True, isomericSmiles=True):
            raise ValueError(f"Raw result target does not match input: {slug}")
        top = routes[0] if routes else None
        nodes = list(walk(top)) if top else []
        reactions = [n for n in nodes if n.get("type") == "reaction"]
        leaves = [n for n in nodes if n.get("type") == "mol" and not n.get("children")]
        classes = sorted({n.get("metadata", {}).get("classification", "unreported") for n in reactions})
        row = {
            "id": slug,
            "name": candidate["name"],
            "pubchem_cid": candidate["pubchem_cid"],
            "smiles": candidate["smiles"],
            "canonical_smiles": canonical,
            "formula": rdMolDescriptors.CalcMolFormula(mol),
            "status": status["status"],
            "route_count": summary["route_count"],
            "top_route_solved": summary["top_route_solved"],
            "top_route_reaction_steps": summary["top_route_steps"],
            "terminal_precursor_count": summary["top_route_precursors"],
            "terminal_precursors_in_stock": summary["top_route_precursors_in_stock"],
            "all_terminal_precursors_in_stock": bool(leaves) and all(n.get("in_stock") is True for n in leaves),
            "reaction_classes": classes,
            "search_score": summary["top_route_search_score"],
            "score_interpretation": "AiZynthFinder route-search score; not yield, probability, or experimental feasibility",
            "result_path": str(result_path.relative_to(root)),
            "status_path": str(status_path.relative_to(root)),
        }
        rows.append(row)
    out_json = base / "candidate_summary.json"
    out_json.write_text(json.dumps({"inputs": inputs, "candidates": rows}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    out_csv = base / "candidate_summary.csv"
    columns = list(rows[0])
    with out_csv.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns)
        writer.writeheader()
        for row in rows:
            writer.writerow({**row, "reaction_classes": "; ".join(row["reaction_classes"])})
    print(json.dumps({"status": "success", "candidates": len(rows), "summary_json": str(out_json.relative_to(root)), "summary_csv": str(out_csv.relative_to(root))}, ensure_ascii=False))


if __name__ == "__main__":
    main()
