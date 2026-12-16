#!/usr/bin/env python3
"""Offline integrity/schema checks for run_epi_suite_batch.py outputs."""
from __future__ import annotations
import argparse, csv, hashlib, json
from pathlib import Path

def main() -> int:
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--input',type=Path,required=True)
    ap.add_argument('--output-dir',type=Path,required=True)
    ap.add_argument('--output',type=Path)
    args=ap.parse_args()
    with args.input.open(newline='',encoding='utf-8-sig') as f: compounds=list(csv.DictReader(f))
    checks=[]
    for row in compounds:
        slug=''.join(c.lower() if c.isalnum() else '_' for c in row['name']).strip('_')
        metadata=json.loads((args.output_dir/f'{slug}.metadata.json').read_text(encoding='utf-8'))
        raw_path=args.output_dir/f'{slug}.raw.json'
        raw_bytes=raw_path.read_bytes(); raw=json.loads(raw_bytes)
        types=[]
        schema_ok=True
        for key in ('meltingPoint','boilingPoint','vaporPressure'):
            block=raw.get(key) or {}; value=block.get('selectedValue') or block.get('estimatedValue') or {}
            types.append(value.get('valueType'))
            schema_ok &= isinstance(value.get('value'),(int,float)) and bool(value.get('units'))
        entries={
          'name_matches':metadata.get('name')==row['name'],
          'http_200':metadata.get('http_status')==200,
          'sha256_matches':hashlib.sha256(raw_bytes).hexdigest()==metadata.get('response_sha256'),
          'selected_schema_present':bool(schema_ok),
          'all_values_marked_estimated':all(v=='ESTIMATED' for v in types),
          'experimental_values_preserved_in_metadata':all(metadata.get(f'{out_name}_experimental_values',[])==(raw.get(key) or {}).get('experimentalValues',[]) for key,out_name in (('meltingPoint','melting_point'),('boilingPoint','boiling_point'),('vaporPressure','vapor_pressure'))),
        }
        checks.append({'name':row['name'],'checks':entries,'status':'success' if all(entries.values()) else 'failed'})
    result={'status':'success' if all(x['status']=='success' for x in checks) and len(checks)==len(compounds) else 'failed','count':len(checks),'checks':checks,'interpretation':'identity, HTTP status, response integrity, API value typing and empty experimental field only; scientific accuracy is not tested'}
    out=args.output or args.output_dir/'validation.json'
    out.parent.mkdir(parents=True,exist_ok=True); out.write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    print(json.dumps({'status':result['status'],'count':result['count'],'output':str(out)},ensure_ascii=False))
    return 0 if result['status']=='success' else 1
if __name__=='__main__': raise SystemExit(main())
