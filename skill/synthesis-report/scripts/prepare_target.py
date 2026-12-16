#!/usr/bin/env python3
"""Validate a target and create a reproducible, model-neutral result workspace."""
from __future__ import annotations
import argparse, json, re, subprocess
from datetime import datetime, timezone
from pathlib import Path
from rdkit import Chem
from rdkit.Chem import Draw, Descriptors, rdMolDescriptors

ROOT = Path(__file__).resolve().parents[3]
MODELS = {
    "aizynthfinder": ("https://github.com/MolecularAI/aizynthfinder", "models/aizynthfinder"),
    "synthex": ("https://github.com/schwallergroup/synthex", "models/synthex"),
    "askcos_context_recommender": ("https://gitlab.com/mlpds_mit/askcosv2/context_recommender", "models/context_recommender"),
    "parrot": ("https://github.com/wangxr0526/Parrot", "models/Parrot"),
    "yield_bert": ("https://github.com/rxn4chemistry/rxn_yields", "models/rxn_yields"),
    "drfp": ("https://github.com/reymond-group/drfp", "models/drfp"),
}

def git_value(path: Path, *args: str) -> str | None:
    try:
        return subprocess.check_output(["git", "-C", str(path), *args], cwd=ROOT, text=True, stderr=subprocess.DEVNULL).strip()
    except Exception:
        return None

def main() -> int:
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--name", required=True)
    ap.add_argument("--smiles", required=True)
    ap.add_argument("--output", help="Output directory; default results/<safe-slug>")
    ap.add_argument("--overwrite-input", action="store_true", help="replace input/manifest/structure only; never touches raw outputs")
    args=ap.parse_args()
    mol=Chem.MolFromSmiles(args.smiles)
    if mol is None:
        ap.error("SMILES could not be parsed by RDKit")
    slug=re.sub(r"[^a-z0-9]+","_",args.name.lower()).strip("_") or "target"
    out=Path(args.output) if args.output else ROOT/"results"/slug
    out=out.resolve()
    if not out.is_relative_to((ROOT/"results").resolve()):
        ap.error("output must remain inside this repository's results directory")
    out.mkdir(parents=True,exist_ok=True)
    for name in ("raw","normalized","tables","figures"):
        (out/name).mkdir(exist_ok=True)
    files={"input":out/"input.json","versions":out/"model_versions.json","image":out/"figures"/"structure.png"}
    conflicts=[str(p.relative_to(ROOT)) for p in files.values() if p.exists()]
    if conflicts and not args.overwrite_input:
        ap.error("refusing to overwrite existing files: "+", ".join(conflicts))
    canonical=Chem.MolToSmiles(mol,canonical=True)
    info={"name":args.name,"slug":slug,"input_smiles":args.smiles,"canonical_smiles":canonical,
          "formula":rdMolDescriptors.CalcMolFormula(mol),"molecular_weight_g_mol":round(Descriptors.MolWt(mol),5),
          "stereochemistry":"unspecified unless encoded in input SMILES","validated_by":"RDKit","validated_at_utc":datetime.now(timezone.utc).isoformat()}
    files["input"].write_text(json.dumps(info,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    versions={"target":slug,"generated_at_utc":datetime.now(timezone.utc).isoformat(),"models":{}}
    for key,(url,rel) in MODELS.items():
        repo=ROOT/rel
        versions["models"][key]={"official_url":url,"branch":git_value(repo,"branch","--show-current"),"commit":git_value(repo,"rev-parse","HEAD"),"status":"not_run","applicability":"not_assessed","raw_output_paths":[],"notes":"No target-specific inference recorded by workspace preparation."}
    files["versions"].write_text(json.dumps(versions,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    Draw.MolToFile(mol,str(files["image"]),size=(900,600),kekulize=True,legend=f"{args.name} | {info['formula']} | {info['molecular_weight_g_mol']:.2f} g/mol")
    failures=out/"failures.md"
    if not failures.exists(): failures.write_text("# 실패 및 미실행 기록\n\n현재까지 실패가 기록되지 않았습니다. 실행 상태는 `model_versions.json`에 기록합니다.\n",encoding="utf-8")
    print(json.dumps({"output":str(out.relative_to(ROOT)),"input":info,"structure":str(files['image'].relative_to(ROOT)),"preserved_existing_raw":True},ensure_ascii=False,indent=2))
    return 0
if __name__=="__main__": raise SystemExit(main())
