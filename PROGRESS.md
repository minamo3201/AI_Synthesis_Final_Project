# PROGRESS.md

Updated: 2026-12-15 (Asia/Seoul)

## Current state

- Correct root: `AI_Synthesis_Final_Project`.
- Git branch: `main`; `origin` points at `https://github.com/minamo3201/AI_Synthesis_Final_Project.git`; read-only `git ls-remote --heads origin` returned no branch refs. Initial local commit: `0985cda`.
- Six official source clones are present under `models/`; their commits and shallow/object-integrity checks are in `logs/repository_verification.md`.
- Professor ZIP is extracted under `reference/` and ignored from Git. Its model results are reference-only.
- `skill/synthesis-report/SKILL.md` and four professor-provided post-processing scripts are in the project-owned Skill directory.
- Project reports currently contain environment inventories and planning, not the final chemistry report.
- Host: Windows build 26300, Windows 11 Home per user environment, Python 3.12.10 x64 and Python 3.7.3 x86 only; RAM 15.69 GB, Intel Iris Xe, no NVIDIA CUDA. Conda, uv, Docker are not on PATH; WSL is not installed. Hypervisor/VBS is reported running while WMI virtualization capability flags were false, so firmware status is conflicting and not conclusively disabled. C: had about 106 GiB free at latest read-only check.
- DRFP, Yield-BERT, AiZynthFinder, and SynthEx have isolated Python environments under ignored project/model paths. DRFP and Yield-BERT held-out metrics were recomputed from 225 and 1,188 stored prediction rows and matched recorded MAE. AiZynthFinder public assets were hash-verified; a non-drug smoke run found a solved one-step route. Parrot public archives were downloaded, CRC-checked, and extracted. ASKCOS official v1/v2 archives passed size, ETag, SHA-256, tar integrity and safe-path checks, then extracted under ignored resources: v1 8 files / 155,027,017 bytes; v2 27 files / 3,128,613,535 bytes. ASKCOS remains uninstalled/unrun pending WSL/Docker. SynthEx schemas, ReactionJSON/RouteJSON validation, transforms, and schema export ran on CPU; its supplied end-to-end offline demo fails on Windows at raw checkpoint SHA-256 verification, so it produced no accepted route result. No selected-drug inference yet.
- Solar Pro 4 quota is reported exhausted; do not call it. Final report must wait for user confirmation when all other work is complete.

## Completed now

- Read existing README, model/environment analysis, logs, and professor Skill/reference.
- Verified `main`, `origin`, and remote currently has no published branch (read-only).
- Created project management docs: `AGENTS.md`, `PROJECT_PLAN.md`, `PROGRESS.md`.
- Added project rules in `AGENTS.md`, Solar Pro 4-only final prose rules to the Skill, a DRFP benchmark runner, pinned Windows CPU environment snapshot, a 225-row held-out result, benchmark table and figure. Initial repo management commit is `0985cda`.
- Installed Yield-BERT CPU dependencies in `.venv/yieldbert`; benchmark runner, 1,188 held-out predictions, scatter figure, CSV summary and lock are recorded.
- Installed AiZynthFinder 4.4.1 in `.venv/aizynthfinder`; PyArrow/NumPy conflict resolved with PyArrow 19.0.1. Six official ONNX/template/ZINC files (790,262,827 bytes total) were downloaded and verified against Zenodo/Figshare metadata. CPU smoke test on acetophenone solved a one-step route (two precursors both in ZINC). Two runs returned the same top route but different route counts (2 vs 4), consistent with stochastic search; model score is not yield.
- Downloaded and CRC-checked five official Parrot archives (832,948,350 compressed bytes; 2,992,744,485 expanded bytes), then safely extracted them into `models/Parrot/`. Parrot itself remains unrun until WSL2 is usable.
- Installed SynthEx's frozen Python 3.12 environment from its official `uv.lock`; official local chemistry CLI checks and four-schema export passed. The no-credential offline demo failed with `checkpoint digest mismatch: strategies.json` on Windows; no live Gemini/API call or route result was produced. Details: `logs/synthex_demo_2026-12-15.md`.
- Inspected ASKCOS container/dependency/model paths. Its official Dockerfile targets a Linux CPU service; official v1/v2 model archives have been downloaded and integrity-checked (see the next bullet).
- Extracted verified ASKCOS v1/v2 archives under ignored model resources and checked actual file counts and expanded byte totals; retained original archives. Package installation, container build and inference are not yet performed.
- Recomputed held-out MAE from stored rows: DRFP 225 rows / 20.804731 percentage points; Yield-BERT 1,188 rows / 4.209542 percentage points. These are benchmark results, not target-drug yield claims.

## Current blockers / gates

- Local Git commits use project-only nonpersonal identity `Codex (AI Synthesis Project) <codex@localhost>`; no email or user/host identity is exposed.
- WSL2/Docker system setup is needed for ASKCOS and Parrot. Official installers are prepared and signature-verified, but not run. WSL is absent. Hypervisor/VBS is active but WMI flags conflict; optional-feature inspection failed without elevation. Do not change firmware settings or reboot without confirmation.
- Yield-BERT completed a CPU run on the official `FullCV_01` held-out set: 2,767 training / 1,188 test rows, MAE 4.209542 percentage points, R-squared 0.948237. Saved checkpoint reference R-squared is 0.948535. Result JSON, scatter figure, summary CSV, runner, and pinned environment are saved. This is an HTE benchmark, not a drug-route estimate.
- User authorized official project downloads up to 5 GB per file and package installs. Downloads above 5 GB, paid APIs, and credentials/login still require confirmation.
- Final drug selection and final Solar Pro 4 report generation require user confirmation.

## Next actions

  1. Obtain confirmation before administrator WSL setup and any required reboot. First run the elevated read-only optional-feature check to resolve WSL/VirtualMachinePlatform states; install Ubuntu 24.04 only after confirmation. Then install Docker Desktop and run ASKCOS CPU service and Parrot CPU inference sequentially.
  3. Resume SynthEx troubleshooting or request a Gemini key/budget only if live planning is needed; no API call is permitted without credentials/paid-use confirmation.
  4. Prepare candidate comparison criteria, but ask before final drug selection. Keep Solar Pro 4 and GitHub push gated.


## DRFP benchmark completed 2026-12-14

- Environment: `.venv/drfp`, CPython 3.12.10, DRFP `0.1.dev1+gf3b713446`, NumPy 2.5.5, scikit-learn 1.10.0, RDKit 2026.9.3, XGBoost 3.4.1. Native Windows CPU; no CUDA. Environment lock snapshot: `skill/synthesis-report/environments/drfp-windows-cpu.lock.txt`.
- Data: official repository `models/drfp/data/az/az-2048-3-true.pkl.gz`, SHA-256 `478a89e504dabe78cc4bc862a1efddb38b47d9bc51fb2f0b5ad342ba02552e50`; split 0; 577 train+validation, 225 test.
- Run: 1000-tree RF, random_state 42, CPU one job; approx 2m40s, repeated after removing an absolute local path from metadata.
- Outcome: MAE 20.804731 percentage points, R² 0.231522. Mean baseline: mean prediction 41.112946%, MAE 26.362973 points, R² -0.062333. These are benchmark metrics, not a drug-route prediction.
- Result: `results/drfp_reference_dataset/heldout_metrics.json`; output contains test row indices/true/predicted yields without copying source reaction SMILES.
- Runner: `skill/synthesis-report/scripts/run_drfp_yield.py`. First PowerShell path invocation and `python -c` quoting attempts failed; corrected using `& .\.venv\drfp\Scripts\python.exe` and stdin scripts. The upstream DRFP RF example script expects an uncompressed `.pkl` missing from the checkout, so the project-owned runner loads the official `.pkl.gz` artifact directly. Upstream source remains unchanged.
