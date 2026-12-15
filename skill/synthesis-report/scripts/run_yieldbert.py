#!/usr/bin/env python
"""Run the official rxn_yields Buchwald-Hartwig FullCV_01 checkpoint on CPU."""
from __future__ import annotations
import argparse, hashlib, json, re, sys
from pathlib import Path
import numpy as np
import pandas as pd
import torch
from transformers import BertConfig, BertForSequenceClassification

ROOT = Path(__file__).resolve().parents[3]
MODEL_DIR = ROOT / "models/rxn_yields/trained_models/buchwald_hartwig/FullCV_01_split_2768/checkpoint-1730-epoch-10"
DATA_FILE = ROOT / "models/rxn_yields/data/Buchwald-Hartwig/Dreher_and_Doyle_input_data.xlsx"
TOKEN_PATTERN = re.compile(r"(\[[^\]]+]|Br?|Cl?|N|O|S|P|F|I|b|c|n|o|s|p|\(|\)|\.|=|#|-|\+|\\|/|:|~|@|\?|>>?|\*|\$|\%[0-9]{2}|[0-9])")

def sha256(path: Path) -> str:
    h=hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''): h.update(chunk)
    return h.hexdigest()

def make_features(texts, vocab, max_len, device):
    cls_id, sep_id, pad_id, unk_id = (vocab[k] for k in ('[CLS]','[SEP]','[PAD]','[UNK]'))
    ids=[]
    for text in texts:
        tokens=TOKEN_PATTERN.findall(str(text))[:max_len-2]
        seq=[cls_id]+[vocab.get(t,unk_id) for t in tokens]+[sep_id]
        ids.append(seq+[pad_id]*(max_len-len(seq)))
    input_ids=torch.tensor(ids,dtype=torch.long,device=device)
    attention_mask=(input_ids != pad_id).long()
    return input_ids,attention_mask

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--sheet',default='FullCV_01')
    ap.add_argument('--split',type=int,default=2768,help='Source notebook convention: train rows are iloc[:split-1].')
    ap.add_argument('--batch-size',type=int,default=8)
    ap.add_argument('--output',type=Path,required=True)
    args=ap.parse_args()
    if not torch.cuda.is_available(): device=torch.device('cpu')
    else: device=torch.device('cpu') # deterministic CPU path for this project
    if not MODEL_DIR.is_dir() or not DATA_FILE.is_file(): raise FileNotFoundError('Required official local checkpoint/data missing')
    checkpoint=MODEL_DIR/'pytorch_model.bin'
    vocab_path=MODEL_DIR/'vocab.txt'
    config=BertConfig.from_pretrained(MODEL_DIR,local_files_only=True)
    config.num_labels=1
    model=BertForSequenceClassification(config)
    state=torch.load(checkpoint,map_location='cpu',weights_only=True)
    model.load_state_dict(state,strict=True)
    model.to(device).eval()
    vocab={line.rstrip('\n'):i for i,line in enumerate(vocab_path.open(encoding='utf-8'))}
    df=pd.read_excel(DATA_FILE,sheet_name=args.sheet)
    split_idx=args.split-1
    if not 0 < split_idx < len(df): raise ValueError(f'Invalid split {args.split} for {len(df)} rows')
    # Use the official repository's exact chemistry-template preprocessing without editing upstream files.
    sys.path.insert(0,str(ROOT/'models/rxn_yields'))
    from rxn_yields.data import generate_buchwald_hartwig_rxns
    rxns=generate_buchwald_hartwig_rxns(df)
    train_y=df['Output'].iloc[:split_idx].to_numpy(dtype=float)
    true_y=df['Output'].iloc[split_idx:].to_numpy(dtype=float)
    mean=float(train_y.mean()); std=float(train_y.std(ddof=1))
    pred_scaled=[]
    max_len=int(json.loads((MODEL_DIR/'model_args.json').read_text(encoding='utf-8'))['max_seq_length'])
    with torch.inference_mode():
        for start in range(split_idx,len(rxns),args.batch_size):
            batch=rxns[start:min(start+args.batch_size,len(rxns))]
            input_ids,mask=make_features(batch,vocab,max_len,device)
            logits=model(input_ids=input_ids,attention_mask=mask).logits.squeeze(-1)
            pred_scaled.extend(logits.cpu().numpy().astype(float).tolist())
    pred=np.clip(np.asarray(pred_scaled)*std+mean,0,100)
    mae=float(np.mean(np.abs(true_y-pred)))
    ss_res=float(np.sum((true_y-pred)**2)); ss_tot=float(np.sum((true_y-true_y.mean())**2))
    r2=float(1-ss_res/ss_tot) if ss_tot else None
    result={
      'status':'success','model':'Yield-BERT / rxn_yields','task':'official Buchwald-Hartwig FullCV_01 held-out reproduction',
      'model_repo_commit':'d9e6b87ce1b881978490d68bfc00021e3b48127a','checkpoint':'FullCV_01_split_2768/checkpoint-1730-epoch-10',
      'checkpoint_sha256':sha256(checkpoint),'data':'Dreher_and_Doyle_input_data.xlsx / FullCV_01',
      'data_sha256':sha256(DATA_FILE),'train_rows':int(split_idx),'test_rows':int(len(true_y)),
      'train_yield_mean_percent':mean,'train_yield_std_percent':std,'prediction_transform':'raw model output * training std + training mean; clip to [0,100] as official notebook',
      'metrics':{'mae_percentage_points':mae,'r2':r2},'device':'CPU','python':sys.version.split()[0],
      'torch':torch.__version__,'transformers':__import__('transformers').__version__,'max_sequence_length':max_len,
      'predictions':[{'source_row_zero_based':int(i),'observed_yield_percent':float(y),'predicted_yield_percent':float(p),'absolute_error_percentage_points':float(abs(y-p))} for i,(y,p) in enumerate(zip(true_y,pred),start=split_idx)],
      'scope_note':'Benchmark only; applies to this Buchwald-Hartwig HTE dataset. Not a general drug-route yield estimate.'}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    print(json.dumps({'status':result['status'],'test_rows':len(pred),'metrics':result['metrics'],'output':str(args.output)},ensure_ascii=False))
if __name__=='__main__': main()
