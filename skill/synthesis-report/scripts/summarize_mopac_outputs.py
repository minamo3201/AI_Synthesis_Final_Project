#!/usr/bin/env python
"""Extract selected reproducibility metadata from retained MOPAC outputs."""
import hashlib
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
OUT_DIR = ROOT / "results" / "mopac_metoprolol"
MANIFEST = OUT_DIR / "input_manifest.json"
SUMMARY = OUT_DIR / "summary.json"
PATTERNS = {
    "heat_of_formation_kcal_mol": r"FINAL HEAT OF FORMATION\s*=\s*(-?[0-9.]+) KCAL/MOL",
    "gradient_norm": r"GRADIENT NORM\s*=\s*([0-9.]+)",
    "homo_ev": r"HOMO LUMO ENERGIES \(EV\)\s*=\s*(-?[0-9.]+)\s+(-?[0-9.]+)",
}


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def main():
    source = json.loads(MANIFEST.read_text(encoding="utf-8"))
    rows = []
    for species in source["species"]:
        name = species["id"]
        output = OUT_DIR / (name + ".out")
        text = output.read_text(encoding="utf-8", errors="replace")
        metrics = {}
        for key, pattern in PATTERNS.items():
            match = re.search(pattern, text)
            if not match:
                raise RuntimeError("Missing {} in {}".format(key, output))
            if key == "homo_ev":
                metrics["homo_ev"] = float(match.group(1))
                metrics["lumo_ev"] = float(match.group(2))
            else:
                metrics[key] = float(match.group(1))
        dipole = re.search(r"^\s*SUM\s+(-?[0-9.]+)\s+(-?[0-9.]+)\s+(-?[0-9.]+)\s+([0-9.]+)\s*$", text, re.M)
        if not dipole:
            raise RuntimeError("Missing total dipole in {}".format(output))
        metrics["dipole_debye"] = float(dipole.group(4))
        success = "* JOB ENDED NORMALLY *" in text
        row = dict(species)
        row.update(metrics)
        row.update({
            "execution_status": "success" if success else "calculation_failed",
            "mopac_output": str(output.relative_to(ROOT)).replace("\\", "/"),
            "mopac_output_sha256": sha256(output),
            "arc_output_sha256": sha256(OUT_DIR / (name + ".arc")),
            "interpretation_limit": "gas-phase PM7 isolated-molecule descriptor; not reaction barrier, kinetics, solvent, experimental condition, or yield",
        })
        if not success:
            raise RuntimeError("MOPAC did not end normally for " + name)
        rows.append(row)
    result = {
        "status": "all_five_isolated_molecule_pm7_optimizations_completed",
        "mopac_version": "23.2.6",
        "mopac_package": "conda-forge mopac=23.2.6, linux-64, Apache-2.0",
        "os": "Ubuntu 24.04.5 LTS under WSL2",
        "device": "CPU; runs were sequential",
        "method": "PM7 gas-phase Cartesian geometry optimization, PRECISE, GNORM=0.1",
        "coordinate_source": "RDKit ETKDGv3 seed 20261215 followed by MMFF94s conformer minimization",
        "species": rows,
        "interpretation": "MOPAC molecular properties are descriptive isolated-species calculations. Total heat of formation values for molecules of different composition must not be compared as reaction energetics. These outputs do not validate route feasibility or reaction conditions.",
    }
    SUMMARY.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"summary": str(SUMMARY), "status": result["status"], "species_count": len(rows)}, indent=2))


if __name__ == "__main__":
    main()
