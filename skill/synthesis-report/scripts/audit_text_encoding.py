#!/usr/bin/env python3
"""Strict UTF-8 and suspicious question-run audit for project text/evidence files."""
from __future__ import annotations
import argparse, hashlib, json, re
from pathlib import Path

TEXT_SUFFIXES={'.md','.py','.json','.jsonl','.csv','.txt','.yaml','.yml','.jsonc','.sh','.log'}
ROOT_FILES={'AGENTS.md','README.md','PROJECT_PLAN.md','PROGRESS.md','opencode.jsonc'}
SCAN_DIRS=('skill/synthesis-report','report','results','logs','reference/ai_synthesis_final_project_example')

def main() -> int:
    root=Path(__file__).resolve().parents[3]
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--output',type=Path,default=root/'logs/utf8_audit_2026-12-16.json')
    args=ap.parse_args()
    out=args.output if args.output.is_absolute() else root/args.output
    paths={root/n for n in ROOT_FILES}
    for rel in SCAN_DIRS:
        p=root/rel
        if p.exists(): paths.update(x for x in p.rglob('*') if x.is_file() and x.suffix.lower() in TEXT_SUFFIXES)
    records=[]; invalid=[]; suspicious=[]
    for p in sorted(paths):
        if not p.is_file() or p.suffix.lower() not in TEXT_SUFFIXES: continue
        if p.resolve()==out.resolve(): continue  # Avoid a self-referential hash in the audit artifact.
        data=p.read_bytes(); rel=p.relative_to(root).as_posix()
        encoding='utf-8-sig'
        if data.startswith((b'\xff\xfe',b'\xfe\xff')): encoding='utf-16'
        try: text=data.decode(encoding,errors='strict'); valid=True
        except UnicodeDecodeError as e: text=''; valid=False; invalid.append({'path':rel,'error':str(e)})
        runs=[]
        if valid:
            for ln,line in enumerate(text.splitlines(),1):
                for m in re.finditer(r'\?{3,}',line):
                    item={'path':rel,'line':ln,'literal_question_run':m.group(0)}; suspicious.append(item); runs.append(item)
        records.append({'path':rel,'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest(),'encoding':encoding,'strict_text_decode':valid,'replacement_character_count':text.count('\ufffd') if valid else None,'question_runs_ge_3':runs})
    result={'status':'pass' if not invalid and not suspicious else 'review_required','scanned_file_count':len(records),'invalid_utf8_count':len(invalid),'replacement_character_count':sum(x['replacement_character_count'] or 0 for x in records),'suspicious_question_run_count':len(suspicious),'invalid_files':invalid,'suspicious_runs':suspicious,'files':records}
    out.parent.mkdir(parents=True,exist_ok=True); out.write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8',newline='')
    print(json.dumps({k:result[k] for k in ('status','scanned_file_count','invalid_utf8_count','replacement_character_count','suspicious_question_run_count','invalid_files','suspicious_runs')},indent=2,ensure_ascii=False))
    return 0 if result['status']=='pass' else 1
if __name__=='__main__': raise SystemExit(main())
