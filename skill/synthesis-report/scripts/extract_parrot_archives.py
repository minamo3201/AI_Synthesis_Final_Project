#!/usr/bin/env python
"""Safely extract official Parrot archives to the paths used by its downloader."""
import argparse, json, stat
from pathlib import Path, PurePosixPath
from zipfile import ZipFile
MAP={
 'USPTO_condition_final.zip':'dataset/source_dataset',
 'pretrain_data.zip':'dataset',
 'Parrot_train_in_USPTO_Condition_enhance.zip':'outputs',
 'best_rcm_model_pretrain.zip':'outputs',
 'best_mlm_model_pretrain.zip':'outputs',
}
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--archive-dir',type=Path,required=True);ap.add_argument('--repo',type=Path,required=True);a=ap.parse_args()
 root=a.repo.resolve();reports=[]
 for name,dest_rel in MAP.items():
  archive=a.archive_dir/name
  if not archive.is_file(): raise FileNotFoundError(archive)
  dest=(root/dest_rel).resolve()
  if not dest.is_relative_to(root): raise RuntimeError('Extraction root escaped repository')
  with ZipFile(archive) as z:
   infos=z.infolist(); bad=z.testzip()
   if bad: raise RuntimeError(f'CRC failure in {name}: {bad}')
   for info in infos:
    path=PurePosixPath(info.filename.replace('\\','/'))
    if path.is_absolute() or '..' in path.parts: raise RuntimeError(f'Unsafe ZIP path: {info.filename}')
    if stat.S_ISLNK(info.external_attr >> 16): raise RuntimeError(f'Symlink entry rejected: {info.filename}')
    target=dest.joinpath(*path.parts).resolve()
    if not target.is_relative_to(root): raise RuntimeError(f'Path escaped repo: {info.filename}')
    if target.exists() and not target.is_dir(): raise FileExistsError(f'Refusing to overwrite: {target}')
   z.extractall(dest)
   reports.append({'archive':name,'files':sum(not i.is_dir() for i in infos),'uncompressed_bytes':sum(i.file_size for i in infos),'crc':'ok','destination':dest_rel})
   print(json.dumps(reports[-1]),flush=True)
 print(json.dumps({'status':'complete','archives':reports},indent=2))
if __name__=='__main__':main()
