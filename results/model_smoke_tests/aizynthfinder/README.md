# AiZynthFinder technical smoke run

This is a non-drug technical smoke test using acetophenone (`CC(=O)c1ccccc1`). It is not a selected candidate or a drug-route result.

The project wrapper run used AiZynthFinder 4.4.1 at official commit `21ff546d5f22331b078390a2f12dc04defc3f39c`, CPU ONNX Runtime, and a five-iteration/60-second/three-transform cap. The first raw CLI run is `acetophenone.json`; the reproducible wrapper run is `acetophenone_project_runner.json`, with summary and stdout log beside it.

Both runs found the same top route: one retrosynthetic step to acetyl chloride and benzene, both in the configured ZINC stock. The wrapper run reported four routes while the first reported two; no random seed was set, so route count is recorded as variable. The top state score was 0.9976287; it is a search score, not yield or experimental probability. The suggested reaction has no model-generated conditions or yield.

Reproduce from the project root after the model assets in ignored `.cache/model-assets/aizynthfinder/` are available:

```powershell
.\.venv\aizynthfinder\Scripts\python.exe skill\synthesis-report\scripts\run_aizynthfinder.py --smiles 'CC(=O)c1ccccc1' --output results\model_smoke_tests\aizynthfinder\rerun.json --iteration-limit 5 --time-limit 60 --max-transforms 3 --return-first
```

Asset paths, versions and SHA-256/MD5 checks are in `model_versions.json` and `logs/aizynthfinder_assets_manifest.json`.
