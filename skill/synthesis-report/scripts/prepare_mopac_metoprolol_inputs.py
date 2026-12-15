#!/usr/bin/env python
"""Create deterministic 3D neutral-molecule starting geometries for MOPAC.

This prepares isolated-molecule PM7 geometry optimizations; it is not a
reaction-barrier, solvent, solid-state, or yield calculation.
"""
import hashlib
import json
from pathlib import Path

from rdkit import Chem
from rdkit.Chem import AllChem


ROOT = Path(__file__).resolve().parents[3]
OUT_DIR = ROOT / "results" / "mopac_metoprolol"
SEED = 20261215
SPECIES = {
    "metoprolol": "CC(C)NCC(COC1=CC=C(C=C1)CCOC)O",
    "4_2_methoxyethyl_phenol": "COCCc1ccc(O)cc1",
    "epichlorohydrin": "ClCC1CO1",
    "isopropylamine": "CC(C)N",
    "metoprolol_glycidyl_ether_intermediate": "COCCc1ccc(OCC2CO2)cc1",
}


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    manifest = {
        "status": "prepared_for_sequential_pm7_gas_phase_geometry_optimization",
        "method": "PM7",
        "device": "CPU",
        "rdkit_seed": SEED,
        "interpretation_limit": "Isolated neutral-molecule optimized structures and electronic properties do not establish reaction feasibility, kinetics/barriers, solvent effects, physical state, or yield.",
        "species": [],
    }
    for name, smiles in SPECIES.items():
        mol = Chem.AddHs(Chem.MolFromSmiles(smiles))
        if mol is None:
            raise ValueError("Could not parse SMILES for " + name)
        if Chem.GetFormalCharge(mol) != 0:
            raise ValueError("Expected neutral species: " + name)
        params = AllChem.ETKDGv3()
        params.randomSeed = SEED
        params.numThreads = 1
        if AllChem.EmbedMolecule(mol, params) != 0:
            raise RuntimeError("ETKDG embedding failed for " + name)
        mmff = AllChem.MMFFGetMoleculeProperties(mol)
        if mmff is None:
            raise RuntimeError("MMFF parameters unavailable for " + name)
        AllChem.MMFFOptimizeMolecule(mol, mmffVariant="MMFF94s", maxIters=1000)
        conf = mol.GetConformer()
        lines = [
            "PM7 PRECISE GNORM=0.1 THREADS=1",
            name + " | MMFF94s starting conformer; RDKit ETKDG seed " + str(SEED),
            "Isolated neutral molecule; gas-phase optimization; not a reaction calculation",
        ]
        for atom in mol.GetAtoms():
            point = conf.GetAtomPosition(atom.GetIdx())
            lines.append("{:<2s} {: .8f} 1 {: .8f} 1 {: .8f} 1".format(
                atom.GetSymbol(), point.x, point.y, point.z
            ))
        input_path = OUT_DIR / (name + ".mop")
        input_path.write_text("\n".join(lines) + "\n", encoding="ascii", newline="\n")
        manifest["species"].append({
            "id": name,
            "smiles": smiles,
            "canonical_smiles": Chem.MolToSmiles(Chem.RemoveHs(mol), canonical=True),
            "atoms_including_hydrogen": mol.GetNumAtoms(),
            "formal_charge": Chem.GetFormalCharge(mol),
            "mopac_input": str(input_path.relative_to(ROOT)).replace("\\", "/"),
            "mopac_input_sha256": sha256(input_path),
        })
    out = OUT_DIR / "input_manifest.json"
    out.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"manifest": str(out), "species_count": len(manifest["species"])}, indent=2))


if __name__ == "__main__":
    main()
