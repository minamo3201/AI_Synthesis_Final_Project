# ASKCOS context recommender inspection

Date: 2026-12-15 (Asia/Seoul)

- Official repository: `https://gitlab.com/mlpds_mit/askcosv2/context_recommender`, clone `models/context_recommender`, commit `d3422bf7681d6dd62abec214ac2ddbb319d6031f` on `main`.
- README provides a Docker or Singularity service workflow, `scripts/download_trained_models.sh`, and HTTP JSON endpoints on port 9901.
- Dockerfile pins Python 3.8.17, TensorFlow CPU 2.7.4, RDKit 2020.09.5, FastAPI 0.95.1, scikit-learn 1.0.2, and SciPy 1.7.3. It sets a CUDA visibility mask but explicitly uses tensorflow-cpu; CPU is intended. Docker build is Linux-oriented and native Windows is not an upstream tested mode.
- The download script retrieves v1 and v2 model archives from Dropbox. A HEAD request confirmed 143,616,845 bytes for v1 and 2,233,152,940 bytes for v2, each below the 5 GB per-file limit. Both official archives were retrieved to the clone's ignored `app/resources/models/context/` folder; sizes match the remote lengths and ETags are `1697595315949835d` and `1697595369887165d` respectively. SHA-256: v1 `409d8be4a95bac701021e799d3c4af1b65fcf7e993b09d00402b114fd59426ce`, v2 `128fa5ef4a03f7bae971c1b72be563dfe3c8b7f0636c46a873d7b1d6431e82bc`.
- Both tar.gz files passed `tar -tzf` (exit 0); v1 has 9 members, v2 has 56, with no unsafe paths. The v2 verbose listing sums to 3,128,613,535 uncompressed bytes.
- Python tarfile metadata independently confirmed v1 contains 8 files totalling 155,027,017 uncompressed bytes (`weights.h5`, solvent-score CSV, JSON and pickles), and v2 contains 27 files totalling 3,128,613,535 uncompressed bytes (SavedModel weight shards, metadata, encoder pickle and reagent rule JSON). No unsafe paths were present.
- Follow-up extraction: both archives were extracted serially under `app/resources/models/context/v1` and `/v2` using Python `tarfile` with path/link safety checks. Actual trees contain 8 files / 155,027,017 bytes for v1 and 27 files / 3,128,613,535 bytes for v2. v1 includes `model.json`, `weights.h5`, solvent scores and four pickle dictionaries; v2 contains the four stage resource trees including encoder/rule/reagent and SavedModel assets referenced by source configuration. Archive files were retained. No package installation or inference was performed.
- No API key is specified by the README endpoints; access is a local HTTP service. Cloud model credentials or paid API use were not observed in this repository's specified inference path.
- Current state: source and both model archives are present and checksummed; weights are still not extracted; service not executable yet. Docker/WSL install requires the pending system setup approval; no install was run.

## Checks and limitations

- Read README, both Dockerfiles, model download script, API entry point, model path configuration, and key dependency pins.
- Initial PowerShell `Invoke-WebRequest -Headers Range` probe failed because PowerShell treats Range as a restricted request header. Resolved using Python `requests` and HTTP range support. First long transfer was interrupted at about 76 MB; the partial was retained and a verified HTTP 206 resume continued from its exact offset without redownloading completed bytes. No file was deleted or restarted.
- One verbose per-member `tar -tvzf` inspection attempt was inefficient and produced an invocation error; it did not modify files. The complete `tar -tzf` archive checks and Python `tarfile` metadata/path audit are the decisive integrity evidence. Downloads, extraction and checks are recorded here; package installation, container build and model service execution remain pending WSL setup.
