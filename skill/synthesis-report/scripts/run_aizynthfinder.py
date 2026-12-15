#!/usr/bin/env python
"""Project-owned wrapper for the official AiZynthFinder CLI."""
import argparse, json, subprocess, sys, tempfile
from pathlib import Path
import yaml
ROOT=Path(__file__).resolve().parents[3]
DEFAULT_ASSETS=ROOT/'.cache/model-assets/aizynthfinder'
def main():
 ap=argparse.ArgumentParser()
 ap.add_argument('--smiles',required=True)
 ap.add_argument('--output',type=Path,required=True)
 ap.add_argument('--assets-dir',type=Path,default=DEFAULT_ASSETS)
 ap.add_argument('--iteration-limit',type=int,default=100)
 ap.add_argument('--time-limit',type=int,default=120)
 ap.add_argument('--timeout-grace',type=int,default=30,help='Maximum seconds after the model search limit before the wrapper terminates the process')
 ap.add_argument('--max-transforms',type=int,default=6)
 ap.add_argument('--return-first',action='store_true')
 a=ap.parse_args()
 output=(ROOT/a.output).resolve() if not a.output.is_absolute() else a.output.resolve()
 if not output.is_relative_to(ROOT): raise ValueError('Output must remain inside the project root')
 if output.exists(): raise FileExistsError(f'Refusing to overwrite output: {output.relative_to(ROOT)}')
 base=a.assets_dir.resolve()/'config.yml'
 if not base.is_file(): raise FileNotFoundError(f'Official AiZynthFinder config missing: {base}')
 cfg=yaml.safe_load(base.read_text(encoding='utf-8'))
 cfg['search']={'iteration_limit':a.iteration_limit,'time_limit':a.time_limit,'max_transforms':a.max_transforms,'return_first':bool(a.return_first)}
 base.parent.mkdir(parents=True,exist_ok=True)
 with tempfile.NamedTemporaryFile('w',encoding='utf-8',suffix='.yml',prefix='project_run_',dir=base.parent,delete=False) as f:
  yaml.safe_dump(cfg,f,sort_keys=False);config_path=Path(f.name)
 output.parent.mkdir(parents=True,exist_ok=True)
 cmd=[sys.executable,'-m','aizynthfinder.interfaces.aizynthcli','--smiles',a.smiles,'--config',str(config_path),'--output',str(output)]
 log=output.with_suffix('.log')
 status_path=output.with_name(output.stem+'_status.json')
 if status_path.exists(): raise FileExistsError(f'Refusing to overwrite status: {status_path.relative_to(ROOT)}')
 try:
  proc=subprocess.run(cmd,cwd=output.parent,text=True,capture_output=True,check=False,timeout=a.time_limit+a.timeout_grace)
  combined=(proc.stdout or '')+'\n'+(proc.stderr or '')
  combined=combined.replace(str(ROOT),'<PROJECT_ROOT>')
  log.write_text(combined,encoding='utf-8')
 except subprocess.TimeoutExpired as exc:
  stdout=exc.stdout.decode(errors='replace') if isinstance(exc.stdout,bytes) else (exc.stdout or '')
  stderr=exc.stderr.decode(errors='replace') if isinstance(exc.stderr,bytes) else (exc.stderr or '')
  log.write_text((stdout+'\n'+stderr+'\nWrapper process timeout after '+str(a.time_limit+a.timeout_grace)+' seconds.\n').replace(str(ROOT),'<PROJECT_ROOT>'),encoding='utf-8')
  status={'status':'timeout','input_smiles':a.smiles,'time_limit_seconds':a.time_limit,'wrapper_timeout_seconds':a.time_limit+a.timeout_grace,'log':str(log.relative_to(ROOT)),'model':'AiZynthFinder','version':'4.4.1'}
  status_path.write_text(json.dumps(status,indent=2)+'\n',encoding='utf-8')
  raise SystemExit(f'AiZynthFinder wrapper timed out after {a.time_limit+a.timeout_grace}s; see {log.relative_to(ROOT)}')
 finally:
  config_path.unlink(missing_ok=True)
 if proc.returncode != 0:
  status={'status':'failed','input_smiles':a.smiles,'exit_code':proc.returncode,'log':str(log.relative_to(ROOT)),'model':'AiZynthFinder','version':'4.4.1'}
  status_path.write_text(json.dumps(status,indent=2)+'\n',encoding='utf-8')
  raise SystemExit(f'AiZynthFinder failed with exit code {proc.returncode}; see {log.relative_to(ROOT)}')
 if not output.is_file(): raise RuntimeError('AiZynthFinder returned success without creating the JSON output')
 routes=json.loads(output.read_text(encoding='utf-8'))
 best=routes[0] if routes else None
 summary={'status':'success','input_smiles':a.smiles,'raw_output':str(output.relative_to(ROOT)),'stdout_log':str(log.relative_to(ROOT)),'route_count':len(routes),'top_route_solved':bool(best and best.get('metadata',{}).get('is_solved',False)),'top_route_steps':best.get('scores',{}).get('number of reactions') if best else None,'top_route_precursors':best.get('scores',{}).get('number of pre-cursors') if best else None,'top_route_precursors_in_stock':best.get('scores',{}).get('number of pre-cursors in stock') if best else None,'top_route_search_score':best.get('scores',{}).get('state score') if best else None,'score_note':'AiZynthFinder search score; not yield or experimental probability','model':'AiZynthFinder','version':'4.4.1'}
 summary_path=output.with_name(output.stem+'_summary.json');summary_path.write_text(json.dumps(summary,indent=2)+'\n',encoding='utf-8')
 status_path.write_text(json.dumps({'status':'success','input_smiles':a.smiles,'elapsed_process_timeout_seconds':a.time_limit+a.timeout_grace,'result':str(output.relative_to(ROOT)),'summary':str(summary_path.relative_to(ROOT)),'log':str(log.relative_to(ROOT))},indent=2)+'\n',encoding='utf-8')
 print(json.dumps(summary,ensure_ascii=False))
if __name__=='__main__':main()
