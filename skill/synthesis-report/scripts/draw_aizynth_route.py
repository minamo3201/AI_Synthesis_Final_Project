#!/usr/bin/env python
"""Draw the top route from an AiZynthFinder tree JSON using RDKit."""
import argparse,json
from pathlib import Path
import matplotlib.pyplot as plt
from rdkit import Chem
from rdkit.Chem import Draw
ROOT=Path(__file__).resolve().parents[3]
def mol_image(smi,size=(480,300)):
 m=Chem.MolFromSmiles(smi)
 if m is None: raise ValueError(f'Invalid molecule SMILES in route output: {smi}')
 return Draw.MolToImage(m,size=size)
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--input',type=Path,required=True);ap.add_argument('--output',type=Path,required=True);a=ap.parse_args()
 source=(ROOT/a.input).resolve() if not a.input.is_absolute() else a.input.resolve()
 output=(ROOT/a.output).resolve() if not a.output.is_absolute() else a.output.resolve()
 if not source.is_relative_to(ROOT) or not output.is_relative_to(ROOT):raise ValueError('Input/output must remain in project root')
 trees=json.loads(source.read_text(encoding='utf-8'))
 if not trees:raise ValueError('AiZynthFinder output contains no routes')
 tree=trees[0];rxn=next((c for c in tree.get('children',[]) if c.get('type')=='reaction'),None)
 if rxn is None:raise ValueError('Top route has no reaction step')
 precursors=[c for c in rxn.get('children',[]) if c.get('type')=='mol']
 if not precursors:raise ValueError('Top reaction has no precursor molecules')
 fig=plt.figure(figsize=(11.5,4.5),facecolor='white')
 fig.text(.5,.94,'AiZynthFinder technical smoke route',ha='center',va='center',fontsize=17,weight='bold')
 fig.text(.5,.885,'Acetophenone input; not a selected drug',ha='center',va='center',fontsize=11,color='#555555')
 ax=fig.add_axes([0,0,1,1]);ax.set_axis_off()
 target=tree['smiles'];target_ax=fig.add_axes([.04,.28,.25,.45]);target_ax.imshow(mol_image(target));target_ax.set_axis_off();fig.text(.165,.22,'TARGET',ha='center',weight='bold',fontsize=11);fig.text(.165,.16,target,ha='center',fontsize=9)
 ax.annotate('',xy=(.53,.5),xytext=(.35,.5),xycoords='figure fraction',arrowprops={'arrowstyle':'->','lw':2.2,'color':'#274c77'})
 start=.55;span=.40;gap=.015;w=(span-gap*(len(precursors)-1))/len(precursors)
 for i,mol in enumerate(precursors):
  x=start+i*(w+gap);box=fig.add_axes([x,.34,w,.35]);box.imshow(mol_image(mol['smiles']));box.set_axis_off()
  y=.27;stock='IN STOCK' if mol.get('in_stock') else 'NOT IN STOCK';color='#287a3c' if mol.get('in_stock') else '#a33b35'
  fig.text(x+w/2,y,stock,ha='center',color=color,weight='bold',fontsize=9)
  fig.text(x+w/2,y-.055,mol['smiles'],ha='center',fontsize=8,wrap=True)
 score=tree.get('scores',{}).get('state score')
 fig.text(.5,.045,f"Top route search score: {score:.4f} (not yield or experimental probability)" if score is not None else 'Search score is not yield or experimental probability',ha='center',fontsize=9,color='#555555')
 output.parent.mkdir(parents=True,exist_ok=True);fig.savefig(output,dpi=180,bbox_inches='tight');plt.close(fig)
 print(f'Wrote {output.relative_to(ROOT)} ({output.stat().st_size} bytes)')
if __name__=='__main__':main()
