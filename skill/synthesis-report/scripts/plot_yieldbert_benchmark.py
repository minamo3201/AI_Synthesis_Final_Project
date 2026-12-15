#!/usr/bin/env python
"""Plot a project-owned Yield-BERT held-out benchmark JSON."""
import argparse, json
from pathlib import Path
import matplotlib.pyplot as plt

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--input',type=Path,required=True)
    p.add_argument('--output',type=Path,required=True)
    a=p.parse_args(); d=json.loads(a.input.read_text(encoding='utf-8'))
    rows=d['predictions']; obs=[r['observed_yield_percent'] for r in rows]; pred=[r['predicted_yield_percent'] for r in rows]
    fig,ax=plt.subplots(figsize=(7.4,6.2),layout='constrained')
    ax.scatter(obs,pred,s=13,alpha=.48,color='#295f98',edgecolors='none',rasterized=True)
    ax.plot([0,100],[0,100],linestyle='--',linewidth=1.3,color='#c44e52',label='Ideal prediction')
    ax.set(xlim=(0,100),ylim=(0,100),xlabel='Observed yield (%)',ylabel='Yield-BERT prediction (%)',title='Yield-BERT: Buchwald-Hartwig held-out benchmark')
    ax.grid(alpha=.2); ax.legend(loc='upper left')
    m=d['metrics']; ax.text(.98,.03,f"MAE = {m['mae_percentage_points']:.2f} percentage points\nR-squared = {m['r2']:.3f}\nN = {len(rows)}",transform=ax.transAxes,ha='right',va='bottom',bbox={'boxstyle':'round,pad=.4','facecolor':'white','alpha':.9,'edgecolor':'#cccccc'})
    a.output.parent.mkdir(parents=True,exist_ok=True); fig.savefig(a.output,dpi=180); plt.close(fig)
    print(f'Wrote {a.output} ({a.output.stat().st_size} bytes)')
if __name__=='__main__': main()
