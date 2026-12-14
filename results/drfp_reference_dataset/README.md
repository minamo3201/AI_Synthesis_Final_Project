# DRFP official AZ held-out benchmark

This folder records a project execution on the benchmark included in the official `reymond-group/drfp` repository. It is not a prediction for a project-selected drug and must not be used as one.

- Source commit: `f3b713446a3c869d56d1f40ae4884e5ade796c83`
- Dataset path in the local source clone: `models/drfp/data/az/az-2048-3-true.pkl.gz`
- Dataset SHA-256: `478a89e504dabe78cc4bc862a1efddb38b47d9bc51fb2f0b5ad342ba02552e50`
- Split: 0; 577 train+validation and 225 test rows
- Model: 2048-bit DRFP (radius 3, rings/H enabled) plus 1000-tree random forest, seed 42
- Runtime: CPU, CPython 3.12.10; see `skill/synthesis-report/environments/drfp-windows-cpu.lock.txt`
- Result and row-aligned predictions: `heldout_metrics.json`

To reproduce after checking out the indicated model commit and creating the locked environment:

```powershell
& .\.venv\drfp\Scripts\python.exe skill\synthesis-report\scripts\run_drfp_yield.py --output results\drfp_reference_dataset\heldout_metrics.json
```

The upstream clone and its dataset are intentionally ignored by this project Git repository. Obtain them from the official URL listed in `README.md`; verify the commit and data SHA-256 before running. The result stores test row indices rather than republishing the dataset's reaction SMILES.
