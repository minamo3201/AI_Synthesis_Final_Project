"""Reproduce the DRFP random-forest held-out benchmark from the bundled AZ split.

This project-owned adapter reads the official gzip artifact directly; the upstream
script expects an uncompressed sibling .pkl that is absent from the shallow checkout.
It leaves the upstream model repository untouched.
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import importlib.metadata
import json
import pickle
from pathlib import Path
from typing import Any

import numpy as np
import sklearn
from drfp import DrfpEncoder
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load_splits(path: Path) -> list[dict[str, Any]]:
    with gzip.open(path, "rb") as stream:
        data = pickle.load(stream)  # Official repository artifact; do not use untrusted pickle files.
    if not isinstance(data, list) or not data:
        raise ValueError(f"Unexpected AZ split payload: {type(data).__name__}")
    for index, split in enumerate(data):
        if not all(key in split for key in ("train", "valid", "test")):
            raise ValueError(f"Split {index} is missing train/valid/test partitions")
    return data


def run(dataset: Path, output: Path, split_index: int, reactions: list[str]) -> dict[str, Any]:
    dataset = dataset.resolve()
    project_root = Path(__file__).resolve().parents[3]
    try:
        dataset_label = dataset.relative_to(project_root).as_posix()
    except ValueError:
        dataset_label = f"external-data/{dataset.name}"
    splits = load_splits(dataset)
    if split_index < 0 or split_index >= len(splits):
        raise ValueError(f"split_index {split_index} is outside 0..{len(splits) - 1}")
    split = splits[split_index]
    x_train = np.concatenate((split["train"]["X"], split["valid"]["X"]))
    y_train = np.concatenate((split["train"]["y"], split["valid"]["y"]))
    x_test = np.asarray(split["test"]["X"])
    y_test = np.asarray(split["test"]["y"])

    model = RandomForestRegressor(n_estimators=1000, random_state=42, n_jobs=1)
    model.fit(x_train, y_train)
    predicted = model.predict(x_test)
    baseline_prediction = float(np.mean(y_train))
    baseline = {
        "prediction_percent": baseline_prediction,
        "mae_percentage_points": float(mean_absolute_error(y_test, np.full_like(y_test, baseline_prediction))),
        "r2": float(r2_score(y_test, np.full_like(y_test, baseline_prediction))),
    }
    metrics = {
        "samples_train_plus_validation": int(len(y_train)),
        "samples_test": int(len(y_test)),
        "mae_percentage_points": float(mean_absolute_error(y_test, predicted)),
        "r2": float(r2_score(y_test, predicted)),
    }
    heldout = [
        {
            "test_row_index": int(index),
            "true_yield_percent": float(actual),
            "predicted_yield_percent": float(estimate),
            "absolute_error_percentage_points": float(abs(actual - estimate)),
        }
        for index, (reaction, actual, estimate) in enumerate(zip(split["test"]["smiles"], y_test, predicted))
    ]

    route_predictions = []
    if reactions:
        fps = DrfpEncoder.encode(
            reactions,
            n_folded_length=2048,
            radius=3,
            rings=True,
            include_hydrogens=True,
        )
        for reaction, fp, estimate in zip(reactions, fps, model.predict(np.asarray(fps))):
            route_predictions.append(
                {
                    "reaction_smiles": reaction,
                    "raw_model_output_percent": float(estimate),
                    "applicability": "not_assessed",
                    "note": "A numeric output is not a valid yield until reaction-class and input-component scope are checked.",
                }
            )

    result = {
        "status": "success",
        "model": "DRFP 2048/radius-3/H-explicit + RandomForestRegressor",
        "source_repository": "https://github.com/reymond-group/drfp",
        "source_commit": "f3b713446a3c869d56d1f40ae4884e5ade796c83",
        "dataset": dataset_label,
        "dataset_sha256": sha256(dataset),
        "split_index_zero_based": split_index,
        "fingerprint": {"dimensions": 2048, "radius": 3, "rings": True, "include_hydrogens": True},
        "regressor": {"n_estimators": 1000, "random_state": 42, "n_jobs": 1},
        "baseline_metrics": baseline,
        "metrics": metrics,
        "versions": {
            "python": __import__("platform").python_version(),
            "drfp": importlib.metadata.version("drfp"),
            "numpy": np.__version__,
            "scikit_learn": sklearn.__version__,
        },
        "heldout_predictions": heldout,
        "route_predictions": route_predictions,
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    return result


def main() -> None:
    project_root = Path(__file__).resolve().parents[3]
    model_root = project_root / "models" / "drfp"
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset", type=Path, default=model_root / "data/az/az-2048-3-true.pkl.gz")
    parser.add_argument("--output", type=Path, default=project_root / "results/drfp_reference_dataset/heldout_metrics.json")
    parser.add_argument("--split-index", type=int, default=0)
    parser.add_argument("--reaction", action="append", default=[], help="Optional reaction SMILES; may be repeated")
    args = parser.parse_args()
    result = run(args.dataset, args.output, args.split_index, args.reaction)
    print(json.dumps({"status": result["status"], "metrics": result["metrics"], "output": str(args.output)}, indent=2))


if __name__ == "__main__":
    main()
