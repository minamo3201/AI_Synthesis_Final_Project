#!/usr/bin/env python
"""Hash the exact Parrot inference assets after a successful run."""
import hashlib
import json
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
REPO = ROOT / "models" / "Parrot"
FILES = [
    REPO / "inference.py",
    REPO / "configs" / "config_inference_use_uspto.yaml",
    REPO / "dataset" / "source_dataset" / "USPTO_condition_final" / "USPTO_condition_alldata_idx.pkl",
    REPO / "outputs" / "Parrot_train_in_USPTO_Condition_enhance" / "pytorch_model.bin",
    REPO / "outputs" / "Parrot_train_in_USPTO_Condition_enhance" / "config.json",
    REPO / "outputs" / "Parrot_train_in_USPTO_Condition_enhance" / "vocab.txt",
]


def record(path):
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for block in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(block)
    return {"path": path.relative_to(ROOT).as_posix(), "bytes": path.stat().st_size, "sha256": digest.hexdigest()}


def main():
    commit = subprocess.check_output(["git", "-C", str(REPO), "rev-parse", "HEAD"], text=True).strip()
    rows = [record(path) for path in FILES]
    manifest = {
        "repository": "https://github.com/wangxr0526/Parrot",
        "branch": "master",
        "commit": commit,
        "environment": "Ubuntu 24.04.5 WSL2; Python 3.7.15; PyTorch 1.13.1 CPU; Transformers 4.18.0; RDKit 2020.09.1",
        "inference_device": "CPU",
        "runs": [
            "results/model_smoke_tests/parrot_wsl_cpu_demo_2026-12-15_status.json",
            "results/candidate_screening/parrot_candidate_conditions_2026-12-15_status.json",
        ],
        "assets": rows,
    }
    output = ROOT / "results" / "model_smoke_tests" / "parrot_wsl_asset_manifest.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"output": output.relative_to(ROOT).as_posix(), "assets": rows}, indent=2))


if __name__ == "__main__":
    main()
