# PROGRESS.md

Updated: 2026-12-14 (Asia/Seoul)

## Current state

- Correct root: `AI_Synthesis_Final_Project`.
- Git branch: `main`; `origin` points at `https://github.com/minamo3201/AI_Synthesis_Final_Project.git`; read-only `git ls-remote --heads origin` returned no branch refs. Initial local commit: `0985cda`.
- Six official source clones are present under `models/`; their commits and shallow/object-integrity checks are in `logs/repository_verification.md`.
- Professor ZIP is extracted under `reference/` and ignored from Git. Its model results are reference-only.
- `skill/synthesis-report/SKILL.md` and four professor-provided post-processing scripts are in the project-owned Skill directory.
- Project reports currently contain environment inventories and planning, not the final chemistry report.
- Host: Windows 11, Python 3.12.10 x64 and Python 3.7.3 x86 only; RAM 15.69 GB, Intel Iris Xe, no NVIDIA CUDA. Conda, uv, Docker are not on PATH; WSL is not installed. C: has about 116.8 GB free after DRFP package setup.
- DRFP and report-utility dependencies are installed only in `.venv/drfp` (ignored). DRFP official AZ split 0 benchmark and MAE comparison figure ran on CPU; no user-selected drug model inference yet. No model weights were additionally downloaded.
- Solar Pro 4 quota is reported exhausted; do not call it. Final report must wait for user confirmation when all other work is complete.

## Completed now

- Read existing README, model/environment analysis, logs, and professor Skill/reference.
- Verified `main`, `origin`, and remote currently has no published branch (read-only).
- Created project management docs: `AGENTS.md`, `PROJECT_PLAN.md`, `PROGRESS.md`.
- Added project rules in `AGENTS.md`, Solar Pro 4-only final prose rules to the Skill, a DRFP benchmark runner, pinned Windows CPU environment snapshot, a 225-row held-out result, benchmark table and figure. Initial repo management commit is `0985cda`.

## Current blockers / gates

- Local Git commits use project-only nonpersonal identity `Codex (AI Synthesis Project) <codex@localhost>`; no email or user/host identity is exposed.
- WSL2/Docker system setup is needed for ASKCOS/Linux-tested Parrot. WSL is absent; an approval question has been sent, but no installation was performed.
- Yield-BERT CPU execution can use the local Buchwald-Hartwig `checkpoint-1730-epoch-10` (26,757,569 bytes total folder; weight file 26,748,635 bytes). Its trained checkpoint needs training-set yield mean/std for denormalization. Local official data includes the source HTE workbook. Windows CPU PyTorch is available for Python 3.12, but the official wheel is 113,671,330 bytes; only read-only index/HEAD checks were done. Installation awaits approval.
- Large official model assets and paid Gemini API calls require confirmation before download/use.
- Final drug selection and final Solar Pro 4 report generation require user confirmation.

## Next actions

1. Commit the verified DRFP execution, plot, environment lock, and logs.
2. On approval, install only within `.venv/yieldbert`, adapt the official checkpoint inference, and evaluate validity and domain fit before any molecule prediction.
3. Continue with other models that require no large assets or system-level changes; WSL/Docker awaits user response.
4. Ask for confirmation only at a listed gate, then continue independent work.


## DRFP benchmark completed 2026-12-14

- Environment: `.venv/drfp`, CPython 3.12.10, DRFP `0.1.dev1+gf3b713446`, NumPy 2.5.5, scikit-learn 1.10.0, RDKit 2026.9.3, XGBoost 3.4.1. Native Windows CPU; no CUDA. Environment lock snapshot: `skill/synthesis-report/environments/drfp-windows-cpu.lock.txt`.
- Data: official repository `models/drfp/data/az/az-2048-3-true.pkl.gz`, SHA-256 `478a89e504dabe78cc4bc862a1efddb38b47d9bc51fb2f0b5ad342ba02552e50`; split 0; 577 train+validation, 225 test.
- Run: 1000-tree RF, random_state 42, CPU one job; approx 2m40s, repeated after removing an absolute local path from metadata.
- Outcome: MAE 20.804731 percentage points, R² 0.231522. Mean baseline: mean prediction 41.112946%, MAE 26.362973 points, R² -0.062333. These are benchmark metrics, not a drug-route prediction.
- Result: `results/drfp_reference_dataset/heldout_metrics.json`; output contains test row indices/true/predicted yields without copying source reaction SMILES.
- Runner: `skill/synthesis-report/scripts/run_drfp_yield.py`. First PowerShell path invocation and `python -c` quoting attempts failed; corrected using `& .\.venv\drfp\Scripts\python.exe` and stdin scripts. The upstream DRFP RF example script expects an uncompressed `.pkl` missing from the checkout, so the project-owned runner loads the official `.pkl.gz` artifact directly. Upstream source remains unchanged.
