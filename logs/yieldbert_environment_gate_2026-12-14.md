# Yield-BERT execution environment inspection

Date: 2026-12-14 (Asia/Seoul)
Root verified: `C:\Users\minal\AI_Synthesis_Final_Project`

## Commands and observations

- `py -0p`: Python 3.12.10 x64 and Python 3.7.3 x86 are the only registered runtimes.
- `Get-Command py,python,pip,wsl,docker`: WSL executable is present, but `wsl --status` and `wsl --list --verbose` in prior inventory report WSL is not installed. Docker/Conda/uv were not found on PATH.
- `.venv\yieldbert\Scripts\python.exe --version`: Python 3.12.10. Its package check confirms `torch`, `rxnfp`, and `simpletransformers` are absent. No packages were installed.
- Inspected `models/rxn_yields/settings.ini`: repository pins Python 3.6-era stack (`torch==1.5.1`, `transformers==2.11.0`, `simpletransformers==0.34.4`, `rxnfp==0.0.7`, etc.). This is not a suitable direct modern Windows/Python 3.12 lock.
- Inspected `models/rxn_yields/trained_models/buchwald_hartwig/FullCV_01_split_2768/checkpoint-1730-epoch-10/`: local BERT regression checkpoint exists; `pytorch_model.bin` is 26,748,635 bytes. All nine checkpoint files total 26,757,569 bytes. The config specifies 12 layers, hidden size 256.
- Inspected official evaluation notebook: its checkpoint predictions are standardized and then denormalized using the training labels' mean/std and clipped to [0, 100]. Therefore inference requires matching training split statistics; raw model output is not a yield percentage.
- Queried official PyTorch CPU wheel index (read-only), identified `torch-2.10.0+cpu-cp312-cp312-win_amd64.whl`; a HEAD request returned 113,671,330 bytes. This is an estimate for the main wheel only, not total dependencies. No wheel downloaded.
- PyTorch official Windows install page says Windows Python support is 3.9?3.12 and supports CPU-only pip install. Source: https://docs.pytorch.org/get-started/locally/ ; official wheel index: https://download.pytorch.org/whl/cpu/torch/

## Status / gate

Yield-BERT is `asset_present / dependency_missing / not_run`; no model output has been produced. Approval is needed before the ~114 MB CPU PyTorch download and dependency installation. WSL2/Docker setup for ASKCOS/Parrot also remains gated on user approval because it changes system state and may require administrator access/reboot.

No errors were encountered in the read-only inspection. No model execution was attempted.
