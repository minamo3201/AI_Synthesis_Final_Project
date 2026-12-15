#!/usr/bin/env python3
"""Export a 3D SDF and static heavy-atom view from an existing MOPAC final geometry."""
from __future__ import annotations
import argparse, json, re
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from rdkit import Chem
from rdkit.Chem import rdMolDescriptors

ROOT=Path(__file__).resolve().parents[3]
def main():
 ap=argparse.ArgumentParser(description=__doc__)
 ap.add_argument('--smiles',required=True); ap.add_argument('--mopac-output',type=Path,required=True); ap.add_argument('--sdf',type=Path,required=True); ap.add_argument('--png',type=Path,required=True)
 a=ap.parse_args(); mol=Chem.AddHs(Chem.MolFromSmiles(a.smiles))
 if mol is None: ap.error('invalid SMILES')
 text=a.mopac_output.read_text(errors='replace')
 groups=[]; rows=None
 for line in text.splitlines():
  if 'CARTESIAN COORDINATES' in line:
   if rows: groups.append(rows)
   rows=[]; continue
  if rows is None: continue
  m=re.match(r'\s*(\d+)\s+([A-Z][a-z]?)\s+(-?\d+(?:\.\d+)?)\s+(-?\d+(?:\.\d+)?)\s+(-?\d+(?:\.\d+)?)\s*$',line)
  if m: rows.append((m.group(2),[float(m.group(i)) for i in (3,4,5)]))
  elif rows: groups.append(rows); rows=None
 if rows: groups.append(rows)
 rows=max(groups,key=len) if groups else []
 if not rows: ap.error('Cartesian coordinate table not found')
 atoms=[x.GetSymbol() for x in mol.GetAtoms()]
 if len(rows)!=len(atoms) or [x[0] for x in rows]!=atoms: ap.error(f'atom identity/order mismatch: output={len(rows)} input={len(atoms)}')
 conf=Chem.Conformer(len(atoms))
 import numpy as np
 xyz=np.array([r[1] for r in rows],dtype=float)
 for i,(x,y,z) in enumerate(xyz): conf.SetAtomPosition(i,(float(x),float(y),float(z)))
 mol.AddConformer(conf,assignId=True)
 mol.SetProp('_Name','Metoprolol PM7 optimized neutral isolated molecule')
 mol.SetProp('Geometry provenance','Existing MOPAC 23.2.6 PM7 output; results/mopac_metoprolol/metoprolol.out')
 mol.SetProp('Interpretation limitation','Gas-phase optimized geometry; not an experimental structure and not reaction accessibility evidence.')
 a.sdf.parent.mkdir(parents=True,exist_ok=True); a.png.parent.mkdir(parents=True,exist_ok=True)
 w=Chem.SDWriter(str(a.sdf)); w.write(mol); w.close()
 heavy=[i for i,x in enumerate(mol.GetAtoms()) if x.GetSymbol()!='H']; ids=set(heavy)
 colors={'C':'#404a59','O':'#d84b49','N':'#4169c1','S':'#e3b341','Cl':'#37a46a'}
 fig=plt.figure(figsize=(8,6)); ax=fig.add_subplot(111,projection='3d')
 for bond in mol.GetBonds():
  i,j=bond.GetBeginAtomIdx(),bond.GetEndAtomIdx()
  if i in ids and j in ids:
   ax.plot(*xyz[[i,j]].T,color='#89929f',linewidth=2.3,alpha=.9,zorder=1)
 for i in heavy:
  atom=mol.GetAtomWithIdx(i); x,y,z=xyz[i]
  ax.scatter([x],[y],[z],s=150 if atom.GetSymbol()!='C' else 82,color=colors.get(atom.GetSymbol(),'#888'),edgecolor='white',linewidth=.8,depthshade=False)
  if atom.GetSymbol()!='C': ax.text(x,y,z+.25,atom.GetSymbol(),ha='center',va='bottom',color=colors.get(atom.GetSymbol(),'#333'),fontsize=9,fontweight='bold')
 spans=np.ptp(xyz[heavy],axis=0); margin=1.4
 ax.set_xlim(xyz[heavy,0].min()-margin,xyz[heavy,0].max()+margin); ax.set_ylim(xyz[heavy,1].min()-margin,xyz[heavy,1].max()+margin); ax.set_zlim(xyz[heavy,2].min()-margin,xyz[heavy,2].max()+margin)
 ax.set_box_aspect(spans+2*margin); ax.set_axis_off(); ax.view_init(elev=23,azim=-58)
 fig.suptitle('Metoprolol | MOPAC PM7 optimized geometry',fontsize=15,fontweight='bold')
 fig.text(.5,.035,'Existing gas-phase neutral-molecule calculation | heavy atoms shown | not experimental or an accessibility score',ha='center',fontsize=8)
 fig.tight_layout(rect=(0,.06,1,.94)); fig.savefig(a.png,dpi=220,bbox_inches='tight'); plt.close(fig)
 eig=np.linalg.eigvalsh(np.cov((xyz[heavy]-xyz[heavy].mean(axis=0)).T))
 print(json.dumps({'status':'success','atoms':len(atoms),'heavy_atoms':len(heavy),'formula':rdMolDescriptors.CalcMolFormula(Chem.RemoveHs(mol)),'sdf':str(a.sdf),'png':str(a.png),'xyz_axis_spans_angstrom':[round(float(x),4) for x in spans],'heavy_atom_coordinate_covariance_eigenvalues_angstrom2':[round(float(x),4) for x in eig],'source_output':str(a.mopac_output)},indent=2))
if __name__=='__main__': main()
