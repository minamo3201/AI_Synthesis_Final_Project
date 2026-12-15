#!/usr/bin/env python
"""Check documented yield-model scope against the selected route transformations.

This is a dataset/input applicability audit, not a yield prediction.
"""
import csv
import gzip
import hashlib
import json
import pickle
from pathlib import Path

from rdkit import Chem


ROOT = Path(__file__).resolve().parents[3]
DRFP_REPO = ROOT / "models" / "drfp"
AZ_CSV = DRFP_REPO / "data" / "az" / "az_no_rdkit.csv"
AZ_FINGERPRINTS = DRFP_REPO / "data" / "az" / "az-2048-3-true.pkl.gz"
CANDIDATES = ROOT / "results" / "candidate_screening" / "condition_inputs_chemistry_reviewed.json"
OUT = ROOT / "results" / "yield_model_scope_assessment.json"

ARYL_HALIDE = Chem.MolFromSmarts("[c]-[Cl,Br,I]")
NH_AMINE = Chem.MolFromSmarts("[N;H1,H2;!$(N-C=O)]")
ARYL_C_N = Chem.MolFromSmarts("[c]-[N;!$(N-C=O)]")


def parsed(smiles):
    try:
        return Chem.MolFromSmiles(str(smiles))
    except Exception:
        return None


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for block in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def main():
    rows = list(csv.DictReader(AZ_CSV.open(encoding="utf-8", newline="")))
    yields = [float(row["yield"]) for row in rows]
    stats = {"rows": len(rows), "yield_min": min(yields), "yield_max": max(yields),
             "yield_mean": sum(yields) / len(yields), "aryl_halide_reactant": 0,
             "n_h_amine_reactant": 0, "aryl_c_n_product": 0,
             "all_three_structural_proxies": 0, "invalid_reactant_or_product": 0}
    for row in rows:
        reactants = parsed(row["reactant_smiles"])
        product = parsed(row["product_smiles"])
        if reactants is None or product is None:
            stats["invalid_reactant_or_product"] += 1
            continue
        aryl_halide = reactants.HasSubstructMatch(ARYL_HALIDE)
        nh_amine = reactants.HasSubstructMatch(NH_AMINE)
        product_aryl_cn = product.HasSubstructMatch(ARYL_C_N)
        stats["aryl_halide_reactant"] += int(aryl_halide)
        stats["n_h_amine_reactant"] += int(nh_amine)
        stats["aryl_c_n_product"] += int(product_aryl_cn)
        stats["all_three_structural_proxies"] += int(aryl_halide and nh_amine and product_aryl_cn)

    with gzip.open(AZ_FINGERPRINTS, "rb") as archive:
        encoded_splits = pickle.load(archive)
    split0 = encoded_splits[0]
    benchmark_split = {
        "fingerprint_data_file": str(AZ_FINGERPRINTS.relative_to(ROOT)).replace("\\", "/"),
        "fingerprint_data_sha256": sha256(AZ_FINGERPRINTS),
        "split_id": 0,
        "train_array_rows": len(split0["train"]["y"]),
        "validation_sample_rows": len(split0["valid"]["y"]),
        "validation_sample_overlaps_training": True,
        "unique_train_rows": len(split0["train"]["y"]),
        "test_rows": len(split0["test"]["y"]),
        "fit_rows_in_project_benchmark_runner": len(split0["train"]["y"]) + len(split0["valid"]["y"]),
    }

    candidate_data = json.loads(CANDIDATES.read_text(encoding="utf-8"))
    candidate_classes = {
        "lidocaine": "aliphatic SN2 amination of a chloroacetamide intermediate",
        "metoprolol_step_2": "phenol O-alkylation with epichlorohydrin to a glycidyl ether",
        "metoprolol_step_3": "amine opening of a glycidyl epoxide",
    }
    target_inputs = []
    for row in candidate_data["selected_reactions"]:
        reactants, product = row["forward_reaction_smiles"].split(">>")
        rxn_id = row["candidate_id"] if row["candidate_id"] == "lidocaine" else "{}_step_{}".format(row["candidate_id"], row["step_order_precursor_to_target"])
        target_inputs.append({
            "reaction_id": rxn_id,
            "reaction_family_review": candidate_classes[rxn_id],
            "reactants_parse": all(parsed(part) is not None for part in reactants.split(".")),
            "product_parse": parsed(product) is not None,
            "reactant_aryl_halide_proxy": bool(parsed(reactants) and parsed(reactants).HasSubstructMatch(ARYL_HALIDE)),
            "reactant_nh_amine_proxy": bool(parsed(reactants) and parsed(reactants).HasSubstructMatch(NH_AMINE)),
            "product_aryl_cn_proxy": bool(parsed(product) and parsed(product).HasSubstructMatch(ARYL_C_N)),
            "yield_inference": "not_run_out_of_domain_for_available_Yield-BERT_checkpoint_and_no validated DRFP scope match",
        })

    result = {
        "status": "scope_audit_only_no_candidate_yield_inference",
        "drfp": {
            "repo": "https://github.com/reymond-group/drfp",
            "commit": "f3b713446a3c869d56d1f40ae4884e5ade796c83",
            "fingerprint": "data-independent encoder; the project's RF predictor was trained only on the official AZ dataset split used in its benchmark",
            "training_scope_file": str(AZ_CSV.relative_to(ROOT)).replace("\\", "/"),
            "training_scope_sha256": sha256(AZ_CSV),
            "training_scope_statistics": stats,
            "benchmark_split_0": benchmark_split,
            "reaction_family_note": "The SMARTS counts are structural proxies, not a formal reaction classifier. However, 706 of 750 source rows show the combined aryl-halide reactant + N-H amine reactant + aryl-C-N product proxy, indicating the available benchmark set is strongly dominated by aryl amination chemistry.",
            "important_input_limit": "upstream encoder script includes reactants, solvent_smiles, and base_smiles in the encoded reaction; candidate conditions are model suggestions, not verified experimental inputs",
            "target_yield_prediction": "not produced; this audit does not establish a validated reaction-class domain or calibration for the candidate transformations",
        },
        "yield_bert": {
            "repo": "https://github.com/rxn4chemistry/rxn_yields",
            "commit": "d9e6b87ce1b881978490d68bfc00021e3b48127a",
            "available_checkpoint": "Dreher and Doyle Buchwald-Hartwig HTE FullCV_01_split_2768",
            "benchmark": "2,767 training / 1,188 held-out, MAE 4.209542 percentage points, R2 0.948237; Dreher-Doyle Buchwald-Hartwig HTE dataset",
            "target_yield_prediction": "not produced; all three reviewed transformations are outside this checkpoint's Buchwald-Hartwig C-N cross-coupling task",
        },
        "candidate_transformations": target_inputs,
        "interpretation": "DRFP may encode any parseable reaction, but representation flexibility is not evidence that the trained yield regressor is calibrated for these routes. Neither benchmark MAE can be transferred as target-route performance. No candidate-specific yield is reportable from current verified evidence.",
    }
    OUT.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"output": str(OUT.relative_to(ROOT)), "drfp_dataset": stats, "benchmark_split_0": benchmark_split, "candidate_transforms": target_inputs}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
