# SynthEx offline execution record

Date: 2026-12-15 (Asia/Seoul)

## Source and environment

- Official clone: `https://github.com/schwallergroup/synthex`, branch `submission`, commit `e4ff392ef0e9bdd58799922444901d6e76e5e6fd`.
- Python: CPython 3.12.10 x64 on Windows.
- Lock: official `uv.lock`; environment created under ignored `models/synthex/.venv` with official uv 0.6.17 installed in the existing DRFP venv to execute the locked setup.
- Core dependencies installed from the lock: RDKit 2023.9.6, Pydantic 2.13.4, PyYAML 6.0.3. The `live` extra added Google Gen AI SDK 1.75.0, but no API key was configured and no live call was attempted.
- No model weights were downloaded for SynthEx. The README estimates around 2 GB disk for its full manuscript environment; observed locked core/live install was much smaller. No GPU required.

## Attempts and outcomes

1. Initial demo command was launched from the repository parent, so its relative `demo/run_demo.py` path was unresolved. Corrected by changing into the repository root.
2. First corrected run created a strategy checkpoint and then failed during its immediate checkpoint read with `ValueError: checkpoint digest mismatch: strategies.json`.
3. Repeated after configuring the clone for LF checkout and after confirming the expected-summary fixture was LF. The failure persisted. The checkpoint writer uses `Path.write_text()` with the default Windows newline conversion, while `digest_file()` checks raw bytes without newline normalization. This is a cross-platform newline/hash incompatibility in the unmodified upstream code path. No upstream source was changed.
4. Attempted the upstream demo pytest, but `pytest` is not included in the frozen runtime dependency set, so collection did not start. No extra testing package was installed solely for this.
5. Independently executed official ReactionJSON and RouteJSON validation commands successfully:

   - `python -m synthex.cli reaction validate examples/reactionjson/bond-break.json` -> `valid reactionjson-1.0`
   - `python -m synthex.cli route validate examples/routejson/two-step-route.json` -> `valid routejson-1.0`
   - `python -m synthex.cli reaction apply examples/reactionjson/bond-break.json` -> `[CH3:1][CH3:2].[CH3:3][CH3:4]`
   - `python -m synthex.cli route render examples/routejson/two-step-route.json` -> two-step rendered route.

## Classification

SynthEx source and dependencies are installed; documented local chemistry transforms and schema validation execute on CPU. The supplied offline pipeline demo is **failed/unverified** due to the checkpoint hash/newline issue. No real SynthEx strategy, route, or API-based model prediction was produced. Live Gemini planning requires a user-provided API key and may incur cost, so it was not called.

Small failed-run manifests and partial checkpoints were retained in `results/model_smoke_tests/synthex/` as evidence. Exploratory duplicate attempts were removed after the root cause was recorded; no model output is claimed from them.

## WSL Linux follow-up

- On 2026-12-15, the same official `submission` commit was run from Ubuntu 24.04.5 WSL2 with Python 3.11.16 and official lock-pinned uv 0.12.9. The environment was isolated at `/home/minal/envs/synthex`; no upstream source modifications were required for execution.
- `uv sync --frozen --python 3.11` completed, then `demo/run_demo.py` returned `SynthEx offline demo: PASS`. `synthex validate-run` verified the complete run manifest and five checkpoints. Full output is in `logs/synthex_wsl_demo_2026-12-15.log`, and artifacts are in `results/model_smoke_tests/synthex_wsl_demo_2026-12-15/`.
- This establishes that checkpoint generation/readback succeeds on the Linux WSL path. It does not prove the earlier Windows digest mismatch was solely newline conversion; the exact Windows-specific cause is not isolated. The offline demo replays synthetic responses and is not a live route prediction. Real-target Gemini planning remains unrun and gated on user credentials/possible cost.
