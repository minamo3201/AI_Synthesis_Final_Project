#!/usr/bin/env python3
"""Read-only report input and target-identity preflight."""
from __future__ import annotations
import argparse, json, re
from pathlib import Path

def main() -> int:
    root=Path(__file__).resolve().parents[3]
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--manifest',type=Path,default=root/'skill/synthesis-report/inputs/solar_report_evidence_manifest.json')
    ap.add_argument('--output',type=Path,help='optional JSON audit output path')
    args=ap.parse_args()
    manifest_path=args.manifest if args.manifest.is_absolute() else root/args.manifest
    data=json.loads(manifest_path.read_text(encoding='utf-8'))
    target=data['target']; errors=[]; checked=set()
    def check(rel: str, required=True):
        p=Path(rel)
        if p.is_absolute() or '..' in p.parts:
            errors.append({'path':rel,'error':'unsafe_path'}); return
        full=root/p; checked.add(rel)
        if not full.is_file() and required: errors.append({'path':rel,'error':'missing_required_file'})
    for rel in data['required_project_files']: check(rel)
    for rel in data.get('reference_only_local_files',[]): check(rel,required=False)
    for rel in data['expected_outputs']: check(rel,required=False)
    idx_path=data['evidence_index']
    idx=json.loads((root/idx_path).read_text(encoding='utf-8')) if (root/idx_path).is_file() else {}
    if idx:
        if idx.get('target','').casefold()!=target['name'].casefold(): errors.append({'path':idx_path,'error':'evidence_index_target_mismatch'})
        refs=[]
        def gather(group):
            if isinstance(group,dict):
                for k,v in group.items():
                    if k in {'files','derived_figures','derived_structures'} and isinstance(v,list): refs.extend(x for x in v if isinstance(x,str))
                    elif k=='related_evidence':
                        refs.extend([v] if isinstance(v,str) else [x for x in v if isinstance(x,str)] if isinstance(v,list) else [])
                    else: gather(v)
            elif isinstance(group,list):
                for v in group: gather(v)
        gather(idx)
        for rel in sorted(set(refs)): check(rel)
    input_path=root/target['input']
    if input_path.is_file():
        inp=json.loads(input_path.read_text(encoding='utf-8'))
        if inp.get('slug')!=target['slug'] or inp.get('name','').casefold()!=target['name'].casefold(): errors.append({'path':target['input'],'error':'input_target_mismatch'})
        if inp.get('canonical_smiles')!=target['expected_smiles']: errors.append({'path':target['input'],'error':'input_smiles_mismatch'})
    version_path=root/'results/metoprolol/model_versions.json'
    if version_path.is_file():
        versions=json.loads(version_path.read_text(encoding='utf-8'))
        if versions.get('target','').casefold()!=target['slug']: errors.append({'path':'results/metoprolol/model_versions.json','error':'model_manifest_target_mismatch'})
        expected={'aizynthfinder','synthex','askcos_context_recommender','parrot','yield_bert','drfp'}
        models=versions.get('models',{})
        if set(models)!=expected: errors.append({'path':'results/metoprolol/model_versions.json','error':'model_set_mismatch','actual':sorted(models)})
        for name,m in models.items():
            if not m.get('official_url') or not re.fullmatch(r'[0-9a-f]{40}',m.get('commit','')): errors.append({'model':name,'error':'source_identity_incomplete'})
            for key,val in m.items():
                values=val if isinstance(val,list) else [val]
                for ref in values:
                    if isinstance(ref,str) and ref.startswith(('logs/','results/','skill/','models/')): check(ref,required=not ref.startswith('models/'))
    # Exclude unrelated molecule output trees from target evidence references.
    for rel in sorted(checked):
        if any(rel.startswith(x) for x in data.get('non_target_roots',[])):
            errors.append({'path':rel,'error':'non_target_evidence_included'})
    result={'status':'success' if not errors else 'failed','target':target['name'],'checked_file_count':len(checked),'required_files_missing':sum(e.get('error')=='missing_required_file' for e in errors),'errors':errors,'expected_outputs_present':{p:(root/p).is_file() for p in data['expected_outputs']},'interpretation':'Checks local file availability, identity and source-manifest shape only; it does not verify scientific validity or model execution.'}
    payload=json.dumps(result,indent=2,ensure_ascii=False)+'\n'
    if args.output:
        out=args.output if args.output.is_absolute() else root/args.output
        out.parent.mkdir(parents=True,exist_ok=True); out.write_text(payload,encoding='utf-8',newline='')
    print(payload,end='')
    return 0 if result['status']=='success' else 1
if __name__=='__main__': raise SystemExit(main())
