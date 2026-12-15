# AiZynthFinder Windows CPU setup and smoke run

Date: 2026-12-14/15 (Asia/Seoul; work crossed midnight)

## Environment

- Source: `https://github.com/MolecularAI/aizynthfinder`, branch `master`, commit `21ff546d5f22331b078390a2f12dc04defc3f39c`, package 4.4.1.
- Isolated venv `.venv/aizynthfinder`; Python 3.12.10; NumPy 1.26.4; ONNX Runtime 1.32.0; RDKit 2023.09.6; pandas 2.3.3; PyArrow 19.0.1. Runtime providers include `CPUExecutionProvider`.
- Install: `py -3.12 -m venv .venv\aizynthfinder`; `.venv\aizynthfinder\Scripts\python.exe -m pip install -e .\models\aizynthfinder`. Lock snapshot: `skill/synthesis-report/environments/aizynthfinder-windows-cpu.lock.txt`.

## Errors and fixes

- First `aizynthcli --help` import failed: PyArrow 26.0.1 required NumPy 2+, while AiZynthFinder pins NumPy <2.0. Dask imports PyArrow at CLI startup. Installed compatible `pyarrow==19.0.1`; `aizynthcli --help` and `download_public_data --help` then passed.
- A version probe tried `aizynthfinder.__version__`, which is not exposed. Corrected the probe to `importlib.metadata.version('aizynthfinder')`; reported 4.4.1.
- First asset checksum comparison used the newer Zenodo 2024 stock MD5 on the older Figshare stock fetched by the official repository script; that comparison failed. Read the official Figshare article API `https://api.figshare.com/v2/articles/12334577`; for file `23086469` (`zinc_stock_17_04_20.hdf5`), it lists size 663,232,280 and MD5 `00de71724ec1d4a8463c1b0d8a5d0941`, matching the downloaded file. Manifest corrected to the correct source checksum and now records `verified`. The other five assets matched Zenodo record 11430881 MD5 values.

## Model asset download and integrity

- Official command: `.venv\aizynthfinder\Scripts\download_public_data.exe .cache\model-assets\aizynthfinder`
- Six assets total 790,262,827 bytes. SHA-256, file sizes, ONNX input/output names, HDF5 root nodes, and source MD5 values are in `logs/aizynthfinder_assets_manifest.json`. All three ONNX networks loaded with `CPUExecutionProvider`; template gzip files opened; the stock HDF5 opened successfully and contains 17,422,831 compounds.
- Aizynth public data stays in ignored `.cache/model-assets/`; neither model files nor stock data enter Git.

## Technical smoke execution

- Input: acetophenone `CC(=O)c1ccccc1`, used only to verify software/model execution; not a selected drug.
- Direct CLI command used search iteration limit 5, time limit 60 s, max transforms 3, and `return_first=True`. Raw output: `results/model_smoke_tests/aizynthfinder/acetophenone.json`.
- Project wrapper `skill/synthesis-report/scripts/run_aizynthfinder.py` was executed with the same caps. Raw output: `results/model_smoke_tests/aizynthfinder/acetophenone_project_runner.json`; summary and captured log are beside it.
- Both runs produced the same top one-step retrosynthesis to acetyl chloride and benzene; both precursors were in ZINC. Initial route count was 2; wrapper re-run route count was 4. The search is stochastic and no seed is set, so this variation is recorded. Top `state score` 0.9976287 is a route-search score, not yield or experimental probability. The source template label was `0.0 Unrecognized`; chemistry still requires manual review.
- CLI emitted `aizynthfinder.log` in the project root; it was moved into `logs/aizynthfinder_smoke_2026-12-14.log` and absolute local workspace paths were redacted to `<PROJECT_ROOT>`.

No drug-specific inference, condition prediction, or yield prediction occurred in this smoke test.
