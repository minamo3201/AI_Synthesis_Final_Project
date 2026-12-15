# Yield-BERT held-out reproduction

This folder contains this project's CPU execution of the official `rxn_yields` Buchwald-Hartwig `FullCV_01_split_2768` checkpoint. It is a benchmark of the repository's own HTE data split, not a drug-specific route estimate.

- Raw normalized result: `heldout_metrics.json` (row-level observed and predicted yields, model/checkpoint/data hashes, metrics).
- Figure: `benchmark_prediction_scatter.png`.
- Model source commit: `d9e6b87ce1b881978490d68bfc00021e3b48127a`.
- Checkpoint and source data are already in the ignored upstream clone under `models/rxn_yields/`; neither is committed here.
- The official notebook stores a checkpoint evaluation R-squared of 0.948535. Our CPU adapter gives R-squared 0.948237 and MAE 4.209542 percentage points on the 1,188-row held-out split; the difference is 0.000298 in R-squared. The saved checkpoint evaluation value is reported separately and the adapter does not claim bit-for-bit reproduction.
- Predictions were transformed using the training set yield mean and sample standard deviation, then clipped to [0, 100], matching the official evaluation notebook.

Re-run from the project root:

```powershell
.\.venv\yieldbert\Scripts\python.exe skill\synthesis-report\scripts\run_yieldbert.py --output results\yieldbert_reference_dataset\heldout_metrics.json
.\.venv\drfp\Scripts\python.exe skill\synthesis-report\scripts\plot_yieldbert_benchmark.py --input results\yieldbert_reference_dataset\heldout_metrics.json --output results\yieldbert_reference_dataset\benchmark_prediction_scatter.png
```
