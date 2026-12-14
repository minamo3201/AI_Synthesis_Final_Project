"""Plot the project-executed DRFP held-out MAE beside its training-mean baseline."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


def main() -> None:
    project_root = Path(__file__).resolve().parents[3]
    default_result = project_root / "results/drfp_reference_dataset/heldout_metrics.json"
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--result", type=Path, default=default_result)
    parser.add_argument("--output", type=Path, default=project_root / "results/drfp_reference_dataset/benchmark_mae.png")
    args = parser.parse_args()
    result = json.loads(args.result.read_text(encoding="utf-8"))
    baseline = result["baseline_metrics"]["mae_percentage_points"]
    model = result["metrics"]["mae_percentage_points"]
    labels = ["Training-mean baseline", "DRFP + random forest"]
    values = [baseline, model]
    colors = ["#8395a7", "#167d9a"]

    fig, ax = plt.subplots(figsize=(7.2, 4.4), layout="constrained")
    bars = ax.bar(labels, values, color=colors, width=0.56)
    ax.bar_label(bars, fmt="%.2f", padding=4, fontsize=10)
    ax.set_ylabel("Mean absolute error (yield percentage points)")
    ax.set_title("Official AZ held-out split 0 (n = 225)")
    ax.set_ylim(0, max(values) * 1.2)
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", alpha=0.22)
    ax.set_axisbelow(True)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(args.output, dpi=180, bbox_inches="tight")
    plt.close(fig)
    print(json.dumps({"status": "success", "output": str(args.output), "mae": values}, indent=2))


if __name__ == "__main__":
    main()
