#!/usr/bin/env python
"""Select candidate reactions with a documented route precedent for exploratory conditions."""
import json
from pathlib import Path

from rdkit import Chem


ROOT = Path(__file__).resolve().parents[3]
BASE = ROOT / "results" / "candidate_screening"
SOURCE = BASE / "condition_inputs_review_only.json"
OUT_JSON = BASE / "condition_inputs_chemistry_reviewed.json"
OUT_TXT = BASE / "condition_inputs_chemistry_reviewed.txt"

EVIDENCE = {
    ("lidocaine", 1): {
        "source": "https://patents.google.com/patent/CN110938012A/en",
        "review": "Patent example explicitly reacts 2-chloro-N-(2,6-dimethylphenyl)acetamide with diethylamine to lidocaine. This is a documented final-stage disconnection; the model route starts from an advanced intermediate.",
    },
    ("metoprolol", 2): {
        "source": "https://patents.google.com/patent/US6252113B1/en",
        "review": "Patent describes O-alkylation of 4-(2-methoxyethyl)phenol with epichlorohydrin to the glycidyl ether intermediate.",
    },
    ("metoprolol", 3): {
        "source": "https://patents.google.com/patent/US6252113B1/en",
        "review": "Patent describes reaction of the glycidyl ether intermediate with isopropylamine to metoprolol.",
    },
}


def main():
    source = json.loads(SOURCE.read_text(encoding="utf-8"))
    selected, excluded = [], []
    for row in source["candidates"]:
        key = (row["candidate_id"], row["step_order_precursor_to_target"])
        evidence = EVIDENCE.get(key)
        if not evidence:
            excluded.append({"candidate_id": key[0], "step": key[1], "reason": "No sufficiently direct precedent identified; excluded from condition inference."})
            continue
        if row["template_classification"] != "0.0 Unrecognized":
            raise ValueError("Expected to preserve the recorded unrecognized template label")
        left, right = row["forward_reaction_smiles"].split(">>")
        if not all(Chem.MolFromSmiles(part) is not None for side in (left, right) for part in side.split(".")):
            raise ValueError("RDKit could not parse selected reaction: " + str(key))
        selected.append({**row, "chemistry_review": "literature_precedent_found; model reaction remains unvalidated", **evidence})

    OUT_JSON.write_text(json.dumps({
        "status": "chemistry_reviewed_for_exploratory_condition_inference",
        "warning": "Literature precedent supports these reaction transformations but does not validate the model route, exact substrate scope, experimental conditions, or predicted conditions. All AiZynthFinder classes remain Unrecognized.",
        "source_manifest": str(SOURCE.relative_to(ROOT)),
        "selected_reactions": selected,
        "excluded_reactions": excluded,
    }, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    OUT_TXT.write_text("\n".join(row["forward_reaction_smiles"] for row in selected) + "\n", encoding="utf-8")
    print(json.dumps({"selected": len(selected), "excluded": len(excluded), "outputs": [str(OUT_JSON.relative_to(ROOT)), str(OUT_TXT.relative_to(ROOT))]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
