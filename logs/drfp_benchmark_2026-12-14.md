# DRFP CPU benchmark execution log

Date: 2026-12-14 (Asia/Seoul)
Project root: `AI_Synthesis_Final_Project`

## Environment

- Python: 3.12.10, isolated venv `.venv/drfp` (ignored by Git), Windows x86_64 CPU.
- Source: `models/drfp`, commit `f3b713446a3c869d56d1f40ae4884e5ade796c83`; editable install reports `0.1.dev1+gf3b713446` because the shallow clone has no reachable version tag. Professor example records DRFP 0.3.7, so package version differs/does not directly match.
- Dependencies used: NumPy 2.5.5, RDKit 2026.9.3, XGBoost 3.4.1, scikit-learn 1.10.0; complete pip freeze snapshot is `skill/synthesis-report/environments/drfp-windows-cpu.lock.txt`.
- No NVIDIA/CUDA path used.

## Input and command

- Official bundled AZ encoded dataset: `models/drfp/data/az/az-2048-3-true.pkl.gz`.
- SHA-256: `478a89e504dabe78cc4bc862a1efddb38b47d9bc51fb2f0b5ad342ba02552e50`.
- Split index: 0. 525 train + 52 validation = 577 fit rows; 225 held-out rows.
- Estimator: `RandomForestRegressor(n_estimators=1000, random_state=42, n_jobs=1)` on precomputed 2048-bit DRFPs, radius 3, rings/H enabled.
- Command: `& .\\.venv\\drfp\\Scripts\\python.exe skill\\synthesis-report\\scripts\\run_drfp_yield.py --output results\\drfp_reference_dataset\\heldout_metrics.json`.

## Result

- Status: success; no prediction/runtime exception.
- Model MAE: 20.804731 percentage points; R²: 0.231522.
- Training-mean baseline: prediction 41.112946%; MAE 26.362973 percentage points; R² -0.062333.
- Metrics exactly reproduce the example's stated held-out values, but were independently run from the official repository dataset and current model code. This is an in-domain benchmark, not a selected drug prediction, and not evidence for arbitrary reaction classes.
- Result JSON keeps test-row index, measured yield, prediction, and absolute error; source reaction SMILES are not copied. It records dataset relative path/hash, source commit, estimator, and runtime versions.
- Current runner: `skill/synthesis-report/scripts/run_drfp_yield.py`. Current environment snapshot: `skill/synthesis-report/environments/drfp-windows-cpu.lock.txt`.

## Attempts, errors, fixes

- First PowerShell invocation used `\\.venv...` without `.` current-directory prefix and failed with “not recognized”. Corrected to call operator + `& .\\.venv\\drfp\\Scripts\\python.exe`.
- A first one-line `python -c` smoke-check was misquoted by PowerShell, producing NameError/SyntaxError. Replaced with a here-string piped to Python; DRFP encoder produced a `(2048,)` fingerprint.
- An intermediate metadata-normalization snippet omitted `import json` and stopped before writing; added the import and reran successfully. It computed baseline metrics and removed source SMILES from the derived result while leaving predictions unchanged.
- Initial packaging installation paused during build dependency resolution, then completed successfully. `scikit-learn` was installed separately for the random forest.
- Static inspection showed upstream `scripts/training/yield_prediction_az_rf.py` opens an uncompressed `.pkl`, which is absent from the shallow checkout; available artifact is `.pkl.gz`. We did not modify the upstream file. The project-owned wrapper loads the official gzip artifact and implements the documented 1000-tree RF protocol.
- Repeated the current runner after changing output metadata format so the saved artifact uses a relative dataset path and excludes source reaction strings. Runtime for this run will be recorded once it exits.

## Limitations

- No target drug was provided or selected; no route-specific yield was computed.
- The random forest is trained/evaluated on the bundled AZ split and must not be generalized to another reaction class or incomplete condition input without a documented applicability assessment.

### DRFP runner correction and environment discovery (2026-12-14)

- Updated `run_drfp_yield.py` to include baseline metrics, row indices without copying official test reaction SMILES, and the installed DRFP package version.
- The first run of that updated version trained the model but failed while serializing metadata: missing `importlib` import (NameError). Added `importlib.metadata`, ran `py_compile`, and reran the whole pipeline successfully. Final successful output SHA-256: `2C7DEEDBD148542B6AB0B9C752290D295DDBF1181B0B501B447C7250F30095D9`; result is 44,933 bytes.
- Final successful rerun reproduces 20.804731 pp MAE / R2 0.231522 with the same split, and baseline 26.362973 pp MAE / R2 -0.062333. It took about three minutes on the CPU.
- `wsl --status` and `wsl --list --verbose` report WSL is not installed and direct to `wsl.exe --install`; no installation or system change performed. Docker, Conda, uv are not on PATH.
- `py -0p` found Python 3.12 x64 and Python 3.7.3 32-bit only. The latter is unsuitable for Parrot's PyTorch CPU wheel environment; no package install attempted for it.

- DRFP visual/office utilities installed in the same ignored CPU venv: Matplotlib 3.11.2 and python-docx 1.2.0. Captured the expanded full dependency lock in `skill/synthesis-report/environments/drfp-windows-cpu.lock.txt`.
- Generated and visually inspected `results/drfp_reference_dataset/benchmark_mae.png`; also generated `benchmark_summary.csv`. Figure values come from the project-run JSON only.

## Final runner result and validation

- A full rerun after adding baseline/row-index metadata exposed a second code defect: the runner referred to `importlib.metadata` without importing `importlib` (NameError after model training). Added the missing import and repeated the entire run successfully.
- Final artifact SHA-256: `2C7DEEDBD148542B6AB0B9C752290D295DDBF1181B0B501B447C7250F30095D9`; 44,933 bytes. The JSON contains only row indices and target/prediction/error fields, with no benchmark reaction SMILES and no local absolute paths.
- Recomputed MAE/R² from the saved 225 predictions and compared each stored truth value to the source official split; all values matched at 1e-12 tolerance. Verified the dataset SHA-256 and figure dimensions 1316 x 812 px.
- `python -m py_compile skill\synthesis-report\scripts\*.py` failed because Python on Windows treated the wildcard as a literal filename (Errno 22). Corrected by iterating the directory in Python and calling `compile()`; all six project scripts compiled.
- Installed plotting/document utilities in `.venv/drfp`: Matplotlib 3.11.2 and python-docx 1.2.0. Updated environment lock with all installed package pins.
- Created benchmark visual `results/drfp_reference_dataset/benchmark_mae.png` and CSV `benchmark_summary.csv`; visually inspected chart against result metrics.
- WSL status check says WSL is not installed. Python launcher shows only 3.12.10 x64 and 3.7.3 32-bit. Asked user asynchronously whether to prepare WSL2/Docker setup; no system installation has been attempted.
