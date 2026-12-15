#!/usr/bin/env python
"""Create review-only forward reaction inputs from saved AiZynthFinder trees."""
import argparse
import csv
import json
from pathlib import Path

from rdkit import Chem


def steps_from_molecule(molecule, depth=0):
    for reaction in molecule.get("children", []):
        if reaction.get("type") != "reaction":
            continue
        precursors = [child for child in reaction.get("children", []) if child.get("type") == "mol"]
        product_smiles = molecule["smiles"]
        reactant_smiles = [precursor["smiles"] for precursor in precursors]
        yield {
            "depth": depth,
            "product_smiles": product_smiles,
            "reactant_smiles": reactant_smiles,
            "forward_reaction_smiles": ".".join(reactant_smiles) + ">>" + product_smiles,
            "template_classification": reaction.get("metadata", {}).get("classification", "unreported"),
            "template_hash": reaction.get("metadata", {}).get("template_hash"),
            "policy_probability": reaction.get("metadata", {}).get("policy_probability"),
            "model_stock_precursors": [p.get("in_stock") for p in precursors],
        }
        for precursor in precursors:
            if precursor.get("children"):
                yield from steps_from_molecule(precursor, depth + 1)


def valid_rxn(smiles):
    left, sep, right = smiles.partition(">>")
    if not sep or not left or not right:
        return False
    sides = (left, right)
    return all(Chem.MolFromSmiles(part) is not None for side in sides for part in side.split("."))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--project-root", type=Path, default=Path(__file__).resolve().parents[3])
    args = parser.parse_args()
    root = args.project_root.resolve()
    base = root / "results" / "candidate_screening"
    candidates = json.loads((base / "input.json").read_text(encoding="utf-8"))["candidates"]
    rows = []
    for candidate in candidates:
        raw_path = base / candidate["id"] / "aizynthfinder.json"
        trees = json.loads(raw_path.read_text(encoding="utf-8"))
        if not trees:
            continue
        # Sort deepest retrosynthetic nodes first to produce a precursor-to-target order.
        route_steps = sorted(steps_from_molecule(trees[0]), key=lambda step: step["depth"], reverse=True)
        for index, step in enumerate(route_steps, start=1):
            step["candidate_id"] = candidate["id"]
            step["step_order_precursor_to_target"] = index
            step["raw_route"] = str(raw_path.relative_to(root))
            step["forward_reaction_smiles_valid_rdkit"] = valid_rxn(step["forward_reaction_smiles"])
            step["conditions_status"] = "not_provided_by_AiZynthFinder; review_required"
            if not step["forward_reaction_smiles_valid_rdkit"]:
                raise ValueError(f"Invalid reaction input generated: {candidate['id']} step {index}")
            rows.append(step)
    out_json = base / "condition_inputs_review_only.json"
    out_json.write_text(json.dumps({
        "status": "review_only_not_executed",
        "warning": "AiZynthFinder suggestions are unreviewed and every top-route reaction is classified Unrecognized; condition model use must wait for chemistry review.",
        "candidates": rows,
    }, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    out_csv = base / "condition_inputs_review_only.csv"
    columns = list(rows[0]) if rows else ["candidate_id", "forward_reaction_smiles"]
    with out_csv.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns)
        writer.writeheader()
        for row in rows:
            writer.writerow({**row, "reactant_smiles": ".".join(row["reactant_smiles"]), "model_stock_precursors": json.dumps(row["model_stock_precursors"])})
    out_txt = base / "condition_inputs_review_only.txt"
    out_txt.write_text("\n".join(row["forward_reaction_smiles"] for row in rows) + ("\n" if rows else ""), encoding="utf-8")
    print(json.dumps({"status": "success", "review_only": True, "reaction_rows": len(rows), "outputs": [str(p.relative_to(root)) for p in (out_json, out_csv, out_txt)]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
