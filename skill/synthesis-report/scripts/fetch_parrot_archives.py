#!/usr/bin/env python
"""Fetch Parrot's five public Google Drive archives without modifying its clone."""
import argparse, hashlib, html.parser, json, re, time
from pathlib import Path
from urllib.parse import urlparse
import requests
FILES=[
 ('USPTO_condition_final.zip','1aX70qzZrJ9TZ9KpqnvUVR8WBxiTwXOsI'),
 ('pretrain_data.zip','1uEqpkF4tPTlLIPdTyWJdXows7hKQbAAc'),
 ('Parrot_train_in_USPTO_Condition_enhance.zip','1gFV2KdVKaLCTeb3nrzopyYHXbM0G_cr_'),
 ('best_rcm_model_pretrain.zip','1bVB89ByGkYjiUtbvEcp1mgwmoKy5Ka2b'),
 ('best_mlm_model_pretrain.zip','1DmHILXSOhUuAzqF0JmRTx1EcOOQ7Bm5O'),
]
class Forms(html.parser.HTMLParser):
 def __init__(self): super().__init__(); self.form=None; self.forms=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag=='form': self.form={'action':a.get('action',''),'fields':{}}
  elif tag=='input' and self.form is not None and a.get('name'): self.form['fields'][a['name']]=a.get('value','')
 def handle_endtag(self,tag):
  if tag=='form' and self.form is not None: self.forms.append(self.form); self.form=None

def public_download(session,fid,dest):
 page=session.get('https://drive.google.com/uc',params={'export':'download','id':fid},timeout=45)
 page.raise_for_status()
 if 'text/html' in page.headers.get('Content-Type',''):
  parser=Forms(); parser.feed(page.text)
  form=next((f for f in parser.forms if f['fields'].get('confirm')),None)
  if not form: raise RuntimeError(f'Could not locate public Drive confirmation form for {dest.name}')
  host=urlparse(form['action']).hostname or ''
  if host not in ('drive.usercontent.google.com','drive.google.com'): raise RuntimeError(f'Unexpected Drive download host: {host}')
  response=session.get(form['action'],params=form['fields'],stream=True,timeout=(45,180))
 else:
  response=page
 response.raise_for_status()
 if 'text/html' in response.headers.get('Content-Type',''): raise RuntimeError(f'Drive returned HTML instead of archive for {dest.name}')
 total=int(response.headers.get('Content-Length','0')); h=hashlib.sha256(); size=0; start=time.time()
 with dest.open('wb') as f:
  for chunk in response.iter_content(chunk_size=8*1024*1024):
   if chunk: f.write(chunk);h.update(chunk);size+=len(chunk)
 response.close()
 return {'file':dest.name,'bytes':size,'content_length':total,'sha256':h.hexdigest(),'seconds':round(time.time()-start,1),'status':'downloaded'}

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--output-dir',type=Path,required=True);a=ap.parse_args();a.output_dir.mkdir(parents=True,exist_ok=True)
 session=requests.Session();out=[]
 for name,fid in FILES:
  dest=a.output_dir/name
  if dest.exists(): raise FileExistsError(f'Refusing to overwrite existing file: {dest}')
  print(f'Downloading {name}',flush=True)
  row=public_download(session,fid,dest);out.append(row);print(json.dumps(row),flush=True)
 print(json.dumps({'status':'complete','files':out},indent=2))
if __name__=='__main__':main()
