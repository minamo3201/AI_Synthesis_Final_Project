#!/usr/bin/env python
"""Draw structures and concise actual AiZynthFinder screening outcomes."""
import argparse
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from rdkit import Chem
from rdkit.Chem import Draw


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--project-root", type=Path, default=Path(__file__).resolve().parents[3])
    args = parser.parse_args()
    root = args.project_root.resolve()
    base = root / "results" / "candidate_screening"
    input_data = json.loads((base / "input.json").read_text(encoding="utf-8"))
    summary = json.loads((base / "candidate_summary.json").read_text(encoding="utf-8"))
    by_id = {row["id"]: row for row in summary["candidates"]}
    output = base / "candidate_structures.png"
    if output.exists():
        raise FileExistsError(f"Refusing to overwrite {output.relative_to(root)}")
    fig, axes = plt.subplots(1, len(input_data["candidates"]), figsize=(15, 5), facecolor="white")
    for ax, candidate in zip(axes, input_data["candidates"]):
        row = by_id[candidate["id"]]
        mol = Chem.MolFromSmiles(candidate["smiles"])
        ax.imshow(Draw.MolToImage(mol, size=(600, 400)))
        ax.axis("off")
        ax.set_title(candidate["name"], fontsize=13, pad=14)
        ax.text(0.5, -0.02, f"{row['formula']}\nAiZynthFinder: {row['top_route_reaction_steps']} step(s); "
                f"terminal stock {row['terminal_precursors_in_stock']}/{row['terminal_precursor_count']}\n"
                "Preliminary screen only; conditions and yields not predicted",
                transform=ax.transAxes, ha="center", va="top", fontsize=9, color="#444444")
    fig.suptitle("Preliminary candidate structures and route-search outputs", fontsize=16, y=1.02)
    fig.tight_layout()
    fig.savefig(output, dpi=180, bbox_inches="tight")
    plt.close(fig)
    print(f"Wrote {output.relative_to(root)} ({output.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
