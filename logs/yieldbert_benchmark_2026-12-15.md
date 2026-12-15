# Yield-BERT CPU benchmark execution

Date: 2026-12-14/15 (Asia/Seoul; work crossed midnight)

## Environment and exact action

- Isolated interpreter: `.venv/yieldbert/Scripts/python.exe`, CPython 3.12.10 x64, Windows CPU.
- Packages: torch 2.10.0+cpu, transformers 4.51.3, RDKit 2026.09.3, pandas 3.1.2, NumPy 2.5.5. `torch.cuda.is_available()` is false. Package snapshot: `skill/synthesis-report/environments/yieldbert-windows-cpu.lock.txt`.
- Source commit: `d9e6b87ce1b881978490d68bfc00021e3b48127a`. Existing checkpoint: `FullCV_01_split_2768/checkpoint-1730-epoch-10`; weight SHA-256 `3e03bdaaff4b50c38bcdba966447562ebc6db71e747391afaeaa1f58320b4210`.
- Official workbook SHA-256 `d7f318abfbb42eaadca482b1e9aa54540eeed60e0089b6a0eb4e75366c31ee2e`. Input and held-out rows are the repository's `FullCV_01` split, not a selected drug.
- Command: `.venv\yieldbert\Scripts\python.exe skill\synthesis-report\scripts\run_yieldbert.py --output results\yieldbert_reference_dataset\heldout_metrics.json`
- The model used CPU. The adapter loaded checkpoint weights strictly (all 201 entries matched), used the repository reaction-template preprocessing and SMILES vocabulary regex, recovered training-label mean/sample standard deviation from rows 0-2766, denormalized model logits, and clipped to [0,100] as the official evaluation notebook specifies.

## Outcome and verification

- Training rows: 2,767. Held-out rows: 1,188.
- MAE: 4.2095422296 percentage points. R?: 0.9482368504.
- Saved checkpoint `eval_results.txt` reference R?: 0.9485352412; difference: 0.0002983908. We report both and do not replace the observed project result.
- Independently inspected JSON row count, checkpoint/data hashes and first/last rows. Generated and visually inspected `benchmark_prediction_scatter.png` (1332x1116 PNG). CSV summary: `benchmark_summary.csv`.
- No per-drug prediction was run; the benchmark score cannot be transferred to another reaction class.

## Attempts and small corrections

- A preliminary `psutil` RAM query failed with `ModuleNotFoundError`; used Windows `GlobalMemoryStatusEx` through `ctypes` instead.
- A first plot title glyph was unsupported in the local font and appeared as `?`; changed it to an ASCII hyphen and regenerated the image.
- During script construction, the project-root module imports were confirmed against the source notebook and checkpoint config. No checkpoint mismatch or prediction failure occurred.
