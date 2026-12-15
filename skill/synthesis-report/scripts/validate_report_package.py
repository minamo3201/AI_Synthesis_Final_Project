#!/usr/bin/env python3
"""Check a generated DOCX and optional PDF; enforce the 20-page submission limit."""
from __future__ import annotations
import argparse, json, zipfile
from pathlib import Path

def main() -> int:
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--docx',type=Path,required=True)
    ap.add_argument('--pdf',type=Path,required=True,help='rendered PDF; page count is measured from this file')
    ap.add_argument('--max-pages',type=int,default=20)
    ap.add_argument('--require-visuals',action='store_true',help='require at least one embedded image and one table in DOCX')
    args=ap.parse_args()
    report={'docx':str(args.docx),'docx_valid':False,'images':0,'tables':0,'pdf':None,'max_pages':args.max_pages,'passed':False,'errors':[]}
    try:
        from docx import Document
        with zipfile.ZipFile(args.docx) as z:
            bad=z.testzip()
            if bad: raise ValueError(f'corrupt DOCX zip member: {bad}')
            report['images']=sum(n.startswith('word/media/') for n in z.namelist())
        doc=Document(args.docx)
        report['paragraphs']=len(doc.paragraphs); report['tables']=len(doc.tables); report['docx_valid']=True
    except Exception as e: report['errors'].append(f'DOCX: {type(e).__name__}: {e}')
    if args.require_visuals and report['docx_valid'] and (not report['images'] or not report['tables']):
        report['errors'].append('required report visuals/tables are missing')
    try:
        from pypdf import PdfReader
        reader=PdfReader(str(args.pdf)); count=len(reader.pages)
        report['pdf']={'path':str(args.pdf),'pages':count,'valid':not reader.is_encrypted}
        if reader.is_encrypted: report['errors'].append('PDF is encrypted')
        if count>args.max_pages: report['errors'].append(f'PDF exceeds page limit: {count}>{args.max_pages}')
    except Exception as e: report['pdf']={'path':str(args.pdf),'valid':False}; report['errors'].append(f'PDF: {type(e).__name__}: {e}')
    report['passed']=report['docx_valid'] and report['pdf'] is not None and report['pdf'].get('valid',False) and not report['errors'] and (not args.require_visuals or bool(report['images'] and report['tables']))
    print(json.dumps(report,indent=2,ensure_ascii=False))
    return 0 if report['passed'] else 1
if __name__=='__main__': raise SystemExit(main())
