# PROGRESS.md

Updated: 2026-12-15 (Asia/Seoul)

## Yield applicability, scoring rubric and Docker recheck

- Rechecked Docker from a separate WSL process: `docker` command absent, `systemctl is-active docker` -> `inactive`; WSL Ubuntu 24.04.5 had 7.1 GiB available RAM, 2 GiB swap unused, and Windows C: had about 96 GB free. No apt, Docker, model, or download process is running. ASKCOS remains **not run**.
- Yield model applicability audit completed without installing packages or running candidate inference. Official DRFP AZ data has 750 rows; 706/750 meet a three-part SMARTS structural proxy for aryl halide + N-H amine -> aryl-C-N, while reviewed Lidocaine and Metoprolol reactions do not. Yield-BERT's verified checkpoint is the Dreher–Doyle Buchwald–Hartwig HTE model and none of these candidate steps is that reaction. No candidate yield is reported. See `report/yield_model_applicability_2026-12-15.md` and its JSON/method script.
- DRFP split review documented that its 52 validation rows overlap the training rows; the project benchmark fit 577 rows with only 525 unique training rows. The separate 225-row test metric remains as previously reported; benchmark performance is not transferred to candidate reactions.
- Metoprolol route/condition comparison is available from the actual AiZynthFinder and Parrot runs in `report/candidate_selection_proposal_2026-12-15.md`: only the two literature-supported downstream steps are considered; its proposed epichlorohydrin synthesis is excluded as unverified. This is still a shortlist proposal; no target is finalized.
- Scoring coverage audit created at `report/score_coverage_audit_2026-12-15.md`. Current gaps: ASKCOS, real-target SynthEx/API (credential/cost gate), final target confirmation, route illustration for selected target, final Skill pipeline validation, and feasible additional analyses. Existing candidate structures and benchmark plots are present; final report is not.
- MOPAC additional analysis is now executed: conda-forge `mopac=23.2.6` installed in `/home/minal/envs/mopac_cpu` (13 MB transaction). Five isolated neutral species were optimized sequentially with PM7 on CPU. All five ended normally with gradient norm <=0.1. Raw `.mop`/`.out`/`.arc` files and SHA-256 summary are in `results/mopac_metoprolol/`; interpretation is limited to gas-phase molecular geometry/descriptors and does not infer reaction barriers or compare heats of formation across different compositions. See `report/mopac_metoprolol_2026-12-15.md`.
- Failed attempts in this audit: an initial PowerShell-quoted Python one-liner failed before executing analysis (`NameError` from malformed quoting); the first scope script imported missing `pandas` from the DRFP environment (`ModuleNotFoundError`). The script was simplified to Python stdlib CSV/gzip/pickle plus the already-installed RDKit environment and completed; no packages were installed. Details in `logs/yield_scope_and_score_audit_2026-12-15.md`.
- Docker install has not been attempted because `sudo -n -v` from this tool process still requires a password. No password was requested or stored. User can run the exact Docker apt setup previously sent in the Ubuntu terminal where sudo authentication was entered.

## WSL model run update

- Ubuntu 24.04.5 LTS starts under WSL2 (`6.18.58.1` kernel); system and user systemd report `running`. Approximately 6.9 GiB RAM was available before inference. Current project check: [WSL model execution log](logs/wsl_model_execution_2026-12-15.md).
- `sudo -n -v` reports a password is required. No password was captured. Docker binaries and rootless helpers are absent; Docker Engine and ASKCOS remain pending the user entering the sudo password directly in Ubuntu.
- Parrot's isolated Linux CPU environment installed from the existing pinned environment specification. Both the official 3-row demo and a 3-row chemistry-reviewed candidate-condition run completed on CPU. Results/status/logs are under `results/model_smoke_tests/` and `results/candidate_screening/`.
- SynthEx official offline demo now passes in Linux: Python 3.11.16, uv 0.12.9, 5 checkpoint files validate. This does not invoke live Gemini or produce a real-drug route. The exact cause of the earlier Windows-only hash mismatch remains not isolated.
- Candidate proposal now ranks Metoprolol first provisionally, Lidocaine second, Propranolol third. No final drug is selected. See `report/candidate_selection_proposal_2026-12-15.md`.

## Current state

- Correct root: `AI_Synthesis_Final_Project`.
- Git branch: `main`; `origin` points at `https://github.com/minamo3201/AI_Synthesis_Final_Project.git`; initial local commit: `0985cda`.
- User authorized push of local commits; pre-push source/large-object scan passed and remote `main` now points to `a6d70dadd5c36c55032d22277ede720143a7edba`. Later commits, if any, are not yet pushed.
- Six official source clones are present under `models/`; their commits and shallow/object-integrity checks are in `logs/repository_verification.md`.
- Professor ZIP is extracted under `reference/` and ignored from Git. Its model results are reference-only.
- `skill/synthesis-report/SKILL.md` and four professor-provided post-processing scripts are in the project-owned Skill directory.
- Project reports currently contain environment inventories and planning, not the final chemistry report.
- Host: CIM confirms Windows 11 Home, build 26300, SKU 101; registry's `ProductName=Windows 10 Home` is stale but `EditionID=Core` also confirms Home. Python 3.12.10 x64 and Python 3.7.3 x86 only; RAM 15.69 GB, Intel Iris Xe, no NVIDIA CUDA. WSL2 Ubuntu 24.04.5 is now confirmed. Windows Hypervisor is active while WMI firmware/SLAT flags previously conflicted; no BIOS changes were made. Docker Desktop Home compatibility remains unestablished by its current supported-edition matrix, so the project is preparing Docker Engine inside Ubuntu WSL.
- DRFP, Yield-BERT, AiZynthFinder, Parrot, and SynthEx now have isolated CPU execution environments/results. DRFP and Yield-BERT held-out metrics were recomputed from 225 and 1,188 stored rows. AiZynthFinder candidate routes were saved. Parrot actual Linux CPU inference succeeded for the official demo and 3 reviewed candidate reactions. SynthEx Linux offline checkpointed demo passed; live target planning remains unrun because it requires Gemini credentials/cost. ASKCOS official v1/v2 archives remain verified/extracted but inference is pending Docker Engine. No final drug selected.
- Solar Pro 4 quota is reported exhausted; do not call it. Final report must wait for user confirmation when all other work is complete.

## Completed now

- Read existing README, model/environment analysis, logs, and professor Skill/reference.
- Verified `main`, `origin`, and remote currently has no published branch (read-only).
- Created project management docs: `AGENTS.md`, `PROJECT_PLAN.md`, `PROGRESS.md`.
- Added project rules in `AGENTS.md`, Solar Pro 4-only final prose rules to the Skill, a DRFP benchmark runner, pinned Windows CPU environment snapshot, a 225-row held-out result, benchmark table and figure. Initial repo management commit is `0985cda`.
- Installed Yield-BERT CPU dependencies in `.venv/yieldbert`; benchmark runner, 1,188 held-out predictions, scatter figure, CSV summary and lock are recorded.
- Installed AiZynthFinder 4.4.1 in `.venv/aizynthfinder`; PyArrow/NumPy conflict resolved with PyArrow 19.0.1. Six official ONNX/template/ZINC files (790,262,827 bytes total) were downloaded and verified against Zenodo/Figshare metadata. CPU smoke test on acetophenone solved a one-step route (two precursors both in ZINC). Two runs returned the same top route but different route counts (2 vs 4), consistent with stochastic search; model score is not yield.
- Downloaded and CRC-checked five official Parrot archives (832,948,350 compressed bytes; 2,992,744,485 expanded bytes), then safely extracted them into `models/Parrot/`. Parrot ran in WSL2 CPU mode using its pinned environment; see its saved outputs and `logs/wsl_model_execution_2026-12-15.md`.
- Installed SynthEx's frozen Windows Python 3.12 and Linux Python 3.11 environments from its official lock. Windows offline demo previously failed with `checkpoint digest mismatch: strategies.json`; the same official simulated offline demo now passes in WSL Linux and validates all five checkpoints. No live Gemini/API call or real-drug SynthEx route has been produced. Details: `logs/synthex_demo_2026-12-15.md` and `logs/wsl_model_execution_2026-12-15.md`.
- Inspected ASKCOS container/dependency/model paths. Its official Dockerfile targets a Linux CPU service; official v1/v2 model archives have been downloaded and integrity-checked (see the next bullet).
- Extracted verified ASKCOS v1/v2 archives under ignored model resources and checked actual file counts and expanded byte totals; retained original archives. Package installation, container build and inference are not yet performed.
- Recomputed held-out MAE from stored rows: DRFP 225 rows / 20.804731 percentage points; Yield-BERT 1,188 rows / 4.209542 percentage points. These are benchmark results, not target-drug yield claims.
- Preliminary target comparison: PubChem propranolol, lidocaine and metoprolol structures passed RDKit parsing and were sequentially searched on AiZynthFinder CPU. All three top routes are marked solved with terminal leaves in the ZINC snapshot: propranolol 1 step (2/2), lidocaine 1 step (2/2), metoprolol 3 steps (4/4). Every reaction class is `0.0 Unrecognized`; the outputs require chemistry review. Patent examples were independently checked: lidocaine’s final disconnection is documented, propranolol’s model reaction differs from documented glycidyl routes, and metoprolol’s later sequence is documented but its proposed epichlorohydrin synthesis remains unverified. Lidocaine is only a provisional route-review lead; no final target was chosen. Inputs, raw routes, timeout/status files, CSV/JSON summary and structure figure are in `results/candidate_screening/`; analysis is in `report/candidate_screening_2026-12-15.md`.
- Prepared and ran Parrot's Linux CPU runner: 30-minute wall limit, live logs, RAM/disk guards and SHA-256 status. The ASKCOS Docker smoke wrapper remains prepared but cannot run until Docker Engine is installed. The portable Parrot CPU environment YAML, ASKCOS README smoke JSON, original review-only inputs, and a three-reaction literature-reviewed subset are saved. Details: `logs/linux_execution_prep_2026-12-15.md` and `logs/wsl_model_execution_2026-12-15.md`.

## Current blockers / gates

- Local Git commits use project-only nonpersonal identity `Codex (AI Synthesis Project) <codex@localhost>`; no email or user/host identity is exposed.
- WSL2 Ubuntu 24.04.5 is running and user/system systemd work. The remaining gate is sudo: `sudo -n -v` reported a password is required. No password was received or stored; ask the user to enter it directly in their Ubuntu terminal before Docker Engine installation. Rootless Docker helpers are also missing, so a rootless deployment does not currently avoid sudo. Docker Desktop support on Windows 11 Home is not established by Docker's listed-edition matrix. See `logs/wsl_model_execution_2026-12-15.md`.
- Yield-BERT completed a CPU run on the official `FullCV_01` held-out set: 2,767 training / 1,188 test rows, MAE 4.209542 percentage points, R-squared 0.948237. Saved checkpoint reference R-squared is 0.948535. Result JSON, scatter figure, summary CSV, runner, and pinned environment are saved. This is an HTE benchmark, not a drug-route estimate.
- User authorized official project downloads up to 5 GB per file and package installs. Downloads above 5 GB, paid APIs, and credentials/login still require confirmation.
- Final drug selection and final Solar Pro 4 report generation require user confirmation.

## Next actions

  1. Ask the user to run `sudo -v` in Ubuntu and enter the password directly; then install and verify Docker Engine from Docker's official Ubuntu 24.04 apt repository. No password is to be copied to chat, scripts, or logs.
  2. Run the prepared ASKCOS CPU Docker smoke test sequentially, reusing extracted model assets and recording resource usage.
  3. Preserve the successful Parrot CPU results and SynthEx Linux offline demo. A real SynthEx target run requires Gemini API credentials and may be paid; wait for explicit user approval/key.
  4. Present `report/candidate_selection_proposal_2026-12-15.md` as a shortlist proposal only; request confirmation before final drug selection. Solar Pro 4 remains disabled. The authorized push through `a6d70da` is complete; newer commits remain unpushed.


## DRFP benchmark completed 2026-12-14

- Environment: `.venv/drfp`, CPython 3.12.10, DRFP `0.1.dev1+gf3b713446`, NumPy 2.5.5, scikit-learn 1.10.0, RDKit 2026.9.3, XGBoost 3.4.1. Native Windows CPU; no CUDA. Environment lock snapshot: `skill/synthesis-report/environments/drfp-windows-cpu.lock.txt`.
- Data: official repository `models/drfp/data/az/az-2048-3-true.pkl.gz`, SHA-256 `478a89e504dabe78cc4bc862a1efddb38b47d9bc51fb2f0b5ad342ba02552e50`; split 0; 577 train+validation, 225 test.
- Run: 1000-tree RF, random_state 42, CPU one job; approx 2m40s, repeated after removing an absolute local path from metadata.
- Outcome: MAE 20.804731 percentage points, R² 0.231522. Mean baseline: mean prediction 41.112946%, MAE 26.362973 points, R² -0.062333. These are benchmark metrics, not a drug-route prediction.
- Result: `results/drfp_reference_dataset/heldout_metrics.json`; output contains test row indices/true/predicted yields without copying source reaction SMILES.
- Runner: `skill/synthesis-report/scripts/run_drfp_yield.py`. First PowerShell path invocation and `python -c` quoting attempts failed; corrected using `& .\.venv\drfp\Scripts\python.exe` and stdin scripts. The upstream DRFP RF example script expects an uncompressed `.pkl` missing from the checkout, so the project-owned runner loads the official `.pkl.gz` artifact directly. Upstream source remains unchanged.
