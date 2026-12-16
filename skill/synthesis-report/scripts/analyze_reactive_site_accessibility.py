#!/usr/bin/env python3
"""Analyze static reactive-site SASA proxies from already completed MOPAC geometries.

This is an RDKit/FreeSASA descriptor workflow, not a Discovery Studio calculation,
reaction trajectory, transition-state model, or validated prediction of reactivity.
It never invokes MOPAC and refuses to overwrite existing outputs.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import re
from pathlib import Path

from rdkit import Chem, rdBase
from rdkit.Chem import rdFreeSASA

ROOT = Path(__file__).resolve().parents[3]
SUMMARY = ROOT / "results/mopac_metoprolol/summary.json"
SPECIES = {
    "4_2_methoxyethyl_phenol": {
        "label": "4-(2-methoxyethyl)phenol",
        "role": "step-1 nucleophile; phenolic O",
        "site": "phenolic oxygen in [c]-[OH]",
    },
    "epichlorohydrin": {
        "label": "epichlorohydrin",
        "role": "step-1 electrophile; chloromethyl substitution site",
        "site": "carbon in [Cl]-[CH2]",
    },
    "metoprolol_glycidyl_ether_intermediate": {
        "label": "Metoprolol glycidyl ether intermediate",
        "role": "step-2 substrate; epoxide opening site",
        "site": "less substituted carbon in a three-membered epoxide ring",
    },
    "isopropylamine": {
        "label": "isopropylamine",
        "role": "step-2 nucleophile; amine nitrogen",
        "site": "primary amine nitrogen [NX3;H2]",
    },
}
# Bondi-like van der Waals radii (angstrom); 1.4 A probe is added by FreeSASA.
VDW_RADII = {1: 1.20, 6: 1.70, 7: 1.55, 8: 1.52, 9: 1.47, 15: 1.80, 16: 1.80, 17: 1.75, 35: 1.85, 53: 1.98}


def parse_coordinates(path: Path):
    text = path.read_text(encoding="utf-8", errors="replace")
    groups, rows = [], None
    pattern = re.compile(r"\s*(\d+)\s+([A-Z][a-z]?)\s+(-?\d+(?:\.\d+)?)\s+(-?\d+(?:\.\d+)?)\s+(-?\d+(?:\.\d+)?)\s*$")
    for line in text.splitlines():
        if "CARTESIAN COORDINATES" in line:
            if rows:
                groups.append(rows)
            rows = []
            continue
        if rows is None:
            continue
        match = pattern.match(line)
        if match:
            rows.append((match.group(2), tuple(float(match.group(i)) for i in (3, 4, 5))))
        elif rows:
            groups.append(rows)
            rows = None
    if rows:
        groups.append(rows)
    return max(groups, key=len) if groups else []


def find_site(mol: Chem.Mol, species_id: str) -> tuple[int, str]:
    if species_id == "4_2_methoxyethyl_phenol":
        query = Chem.MolFromSmarts("[c]-[O;H1]")
        hits = mol.GetSubstructMatches(query)
        if len(hits) != 1:
            raise ValueError(f"expected one phenolic OH, found {len(hits)}")
        return hits[0][1], "phenolic O"
    if species_id == "epichlorohydrin":
        query = Chem.MolFromSmarts("[Cl]-[CH2]")
        hits = mol.GetSubstructMatches(query)
        if len(hits) != 1:
            raise ValueError(f"expected one chloromethyl group, found {len(hits)}")
        return hits[0][1], "chloromethyl C"
    if species_id == "metoprolol_glycidyl_ether_intermediate":
        candidates = []
        for ring in mol.GetRingInfo().AtomRings():
            if len(ring) != 3:
                continue
            atoms = [mol.GetAtomWithIdx(i) for i in ring]
            if sum(a.GetAtomicNum() == 8 for a in atoms) != 1 or sum(a.GetAtomicNum() == 6 for a in atoms) != 2:
                continue
            ring_set = set(ring)
            carbons = [a for a in atoms if a.GetAtomicNum() == 6]
            carbons.sort(key=lambda a: sum(n.GetAtomicNum() > 1 and n.GetIdx() not in ring_set for n in a.GetNeighbors()))
            if len(carbons) == 2:
                candidates.append(carbons[0].GetIdx())
        if len(set(candidates)) != 1:
            raise ValueError(f"expected one glycidyl epoxide ring, found {candidates}")
        return candidates[0], "less substituted epoxide C"
    if species_id == "isopropylamine":
        query = Chem.MolFromSmarts("[NX3;H2;!R]")
        hits = mol.GetSubstructMatches(query)
        if len(hits) != 1:
            raise ValueError(f"expected one primary amine N, found {len(hits)}")
        return hits[0][0], "amine N"
    raise KeyError(species_id)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--output-dir", type=Path, default=ROOT / "results/metoprolol/reactive_site_accessibility")
    args = ap.parse_args()
    output = args.output_dir if args.output_dir.is_absolute() else ROOT / args.output_dir
    if output.exists() and any(output.iterdir()):
        raise SystemExit(f"refusing to overwrite non-empty output directory: {output}")
    output.mkdir(parents=True, exist_ok=True)
    summary = json.loads(SUMMARY.read_text(encoding="utf-8"))
    by_id = {item["id"]: item for item in summary["species"]}
    records = []
    for species_id, meta in SPECIES.items():
        item = by_id[species_id]
        if item.get("execution_status") != "success":
            raise ValueError(f"MOPAC source status is not success for {species_id}")
        source = ROOT / item["mopac_output"]
        raw_bytes = source.read_bytes()
        if hashlib.sha256(raw_bytes).hexdigest() != item["mopac_output_sha256"]:
            raise ValueError(f"MOPAC output hash mismatch: {source}")
        mol = Chem.AddHs(Chem.MolFromSmiles(item["canonical_smiles"]))
        rows = parse_coordinates(source)
        symbols = [a.GetSymbol() for a in mol.GetAtoms()]
        if len(rows) != len(symbols) or [row[0] for row in rows] != symbols:
            raise ValueError(f"coordinate atom identity/order mismatch for {species_id}")
        conf = Chem.Conformer(len(symbols))
        for index, row in enumerate(rows):
            conf.SetAtomPosition(index, row[1])
        mol.AddConformer(conf, assignId=True)
        site_idx, site_label = find_site(mol, species_id)
        radii = []
        for atom in mol.GetAtoms():
            if atom.GetAtomicNum() not in VDW_RADII:
                raise ValueError(f"missing vdw radius for atomic number {atom.GetAtomicNum()}")
            radii.append(VDW_RADII[atom.GetAtomicNum()])
        opts = rdFreeSASA.SASAOpts()
        opts.probeRadius = 1.4
        total = rdFreeSASA.CalcSASA(mol, radii, confIdx=0, opts=opts)
        atom = mol.GetAtomWithIdx(site_idx)
        site_sasa = atom.GetDoubleProp("SASA")
        heavy_neighbors = sum(n.GetAtomicNum() > 1 for n in atom.GetNeighbors())
        record = {
            "species_id": species_id,
            "name": meta["label"],
            "role": meta["role"],
            "reactive_site_rule": meta["site"],
            "selected_atom_index_zero_based": site_idx,
            "selected_atom_label": site_label,
            "element": atom.GetSymbol(),
            "heavy_atom_neighbor_count": heavy_neighbors,
            "selected_atom_SASA_A2": round(site_sasa, 3),
            "whole_molecule_SASA_A2": round(total, 3),
            "coordinate_source": item["mopac_output"],
            "coordinate_source_sha256": item["mopac_output_sha256"],
            "method": "RDKit 2023.09.6 FreeSASA, Lee-Richards default, explicit Bondi-like radii and 1.4 A probe, one neutral MOPAC PM7 gas-phase optimized conformer",
            "interpretation_limit": "Static isolated-conformer surface exposure proxy only; not a Discovery Studio output, reaction trajectory, transition-state accessibility, rate/selectivity, solvent ensemble, or yield.",
        }
        records.append(record)
        # Keep an inspectable copy of the same existing PM7 geometry for DS import.
        mol.SetProp("_Name", meta["label"] + " | existing MOPAC PM7 geometry")
        mol.SetProp("Geometry source", item["mopac_output"])
        mol.SetProp("Geometry source SHA-256", item["mopac_output_sha256"])
        mol.SetProp("Use limitation", record["interpretation_limit"])
        writer = Chem.SDWriter(str(output / f"{species_id}.sdf"))
        writer.write(mol)
        writer.close()
        # RDKit pads SD property headers with trailing spaces; strip only line-end
        # whitespace so text diffs remain clean while the SD records stay parseable.
        sdf_path = output / f"{species_id}.sdf"
        lines = sdf_path.read_text(encoding="utf-8").splitlines()
        sdf_path.write_text("\n".join(line.rstrip() for line in lines) + "\n", encoding="utf-8", newline="")
    (output / "analysis.json").write_text(json.dumps({
        "status": "success_static_rdkit_sasa_proxy",
        "target": "Metoprolol route reactants and intermediate",
        "rdkit_version": rdBase.rdkitVersion,
        "mopac_recalculated": False,
        "discovery_studio_calculation_performed": False,
        "records": records,
    }, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    with (output / "site_sasa.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(records[0]))
        writer.writeheader()
        writer.writerows(records)
    print(json.dumps({"status": "success", "records": records, "output_dir": str(output)}, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
