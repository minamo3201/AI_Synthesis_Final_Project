# WSL model execution update

Date: 2026-12-15 (Asia/Seoul)

## Ubuntu and resources

- `wsl -l -v`: `Ubuntu-24.04`, WSL version 2. `wsl -d Ubuntu-24.04` starts a normal user `<WSL_USER>` session.
- `/etc/os-release`: Ubuntu 24.04.5 LTS (`noble`); kernel `6.18.58.1-microsoft-standard-WSL2`; `systemctl is-system-running` -> `running`; `systemctl --user is-system-running` -> `running`.
- At start: 7.0 GiB MemAvailable, 100 GB Windows C: free. During Parrot environment installation the lowest observed MemAvailable was 6.6 GiB; no memory pressure or swap use was observed. After setup C: had about 96 GB free.
- `sudo -n -v` -> exit 1, `sudo: a password is required`. No password was requested in a tool, captured, or written. Docker Engine install is paused pending the user's direct password entry.
- No Docker binaries/helpers (`dockerd`, `docker`, `rootlesskit`, `newuidmap`, `newgidmap`, `slirp4netns`, `iptables`) are installed. `unshare -Ur true` and the user systemd manager work; `/etc/subuid` and `/etc/subgid` both contain `<WSL_USER>:100000:65536`. The Docker rootless prerequisites are still absent, so this does not remove the need for sudo to install them. Rootful Docker Engine remains the simpler ASKCOS route after sudo is available.

## Parrot Linux environment

- Used official micromamba 2.10.0 (`https://micro.mamba.pm/api/micromamba/linux-64/latest`) in the user's home, not system Python. Created `<WSL_HOME>/envs/parrot_cpu` from the project-owned copy of Parrot's official CPU environment YAML. Python 3.7.15, PyTorch 1.13.1 CPU, RDKit 2020.09.1, Transformers 4.18.0; `torch.cuda.is_available()` -> `False`.
- Resolver transaction: 89 conda packages / 438 MB, plus upstream-pinned pip dependencies. The existing Parrot checkpoint/dataset under `models/Parrot/` were reused; no model archive was downloaded again.
- Install attempts: initial wrapper command had a shell-quoting syntax error before execution. First micromamba archive extraction failed because Ubuntu's base install lacks the `bzip2` executable. A second attempt extracted with Python's standard-library `tarfile`, then micromamba refused its non-empty default root without explicit `MAMBA_ROOT_PREFIX`; the script was corrected to export the explicit root. Successful third attempt used the retained local archive, completed the environment, and passed the import/device checks. Complete command output is in `logs/parrot_wsl_environment_2026-12-15.log`.
- Runner: `skill/synthesis-report/scripts/run_parrot_cpu.py`; `--gpu -1 --num_workers 1 --inference_batch_size 1`; outer 1,900-second timeout, runner 1,800-second timeout, 4 GiB preflight/2 GiB abort threshold.
- Official demo: 3 input reactions, exit 0, elapsed 8 s, 3,904-byte CSV; result SHA-256 `c0c8468fcdbdf66a41f4cd328dad7684cc0419193670ab8e17ec6b50bc85857a`. Status/log/result are in `results/model_smoke_tests/parrot_wsl_cpu_demo_2026-12-15*`.
- Candidate condition exploration: selected only (a) lidocaine's chloroacetamide + diethylamine final step, and (b) metoprolol glycidylation/ring-opening steps, each with a direct patent precedent. Excluded all propranolol and the AiZynthFinder suggestion to make epichlorohydrin from allyl chloride/mCPBA. The patent examples directly document the selected transformations (`CN110938012A`, `US6252113B1`). Input manifest/script: `results/candidate_screening/condition_inputs_chemistry_reviewed.json`, `skill/synthesis-report/scripts/select_chemistry_reviewed_condition_inputs.py`.
- Candidate Parrot inference: 3 reactions / 45 top-k rows, exit 0, elapsed 7 s, output SHA-256 `106c96883dc219f81b1d2e00204ec55fd38a30badebc3c79f4b7ace4af3665bf`. Top-1 output: lidocaine final step ethanol (`CCO`), score -2.3925; metoprolol phenol/epichlorohydrin step water (`O`) and NaOH (`[Na+].[OH-]`), score -1.224; metoprolol epoxide/isopropylamine step isopropanol (`CC(C)O`), score -1.2225. Temperature inference is disabled by the selected official config. These scores are raw ranking scores, not yields, probabilities, or evidence of experimental conditions. Lidocaine's predicted ethanol differs from the cited patent's n-hexane/reflux example. The two metoprolol top-1 solvent/reagent sets match the cited patent's aqueous-base and isopropanol routes; temperatures and full process conditions remain unpredicted. Outputs/status/log under `results/candidate_screening/parrot_candidate_conditions_2026-12-15*`.

## SynthEx Linux checkpoint verification

- The prior Windows offline demo failed at `strategies.json` digest verification. This Linux run used the same official `submission` source commit `e4ff392ef0e9bdd58799922444901d6e76e5e6fd`, isolated Python 3.11.16 and the lock-pinned uv 0.12.9. uv environment: `<WSL_HOME>/envs/synthex`; Python runtime and package cache stay in the WSL home.
- `uv sync --frozen --python 3.11` installed the 10 locked core packages (including RDKit 2023.9.6); no Gemini/API credentials or external service were used.
- The official simulated offline demo passed in 32 seconds; all 5 checkpoints validated: `SynthEx offline demo: PASS`, and `synthex validate-run` returned `valid run-manifest-1.0: complete, 5 checkpoint(s)`. Artifacts are in `results/model_smoke_tests/synthex_wsl_demo_2026-12-15/`.
- This demonstrates that checkpoint creation/readback works on this Linux/DrvFs path. It makes the prior Windows newline-conversion diagnosis plausible, but does not isolate which Windows-specific factor caused that earlier digest mismatch. No SynthEx real-target or live Gemini prediction was performed. Live planning remains gated on a user key and may incur cost.
- After the run, WSL Git initially displayed many upstream clone files as changed. Byte hashes of tracked files match `HEAD`; `git diff --ignore-space-at-eol` is empty and the observed differences are line-ending/stat metadata from the Windows/WSL checkout. `git restore --worktree --source=HEAD -- .` was applied only after confirming the whitespace-only diff, to re-materialize the exact official checkout. The source code, lock, and commit were not edited; no upstream commit was made. Subsequent WSL Git status still reports stat/line-ending metadata on `/mnt/c`; ignore it only after checking blob hashes, and do not stage upstream clone contents.

## Pending

- Docker Engine is not installed or running. Wait for user to run `sudo -v` interactively in Ubuntu, then install from Docker's official Ubuntu 24.04 apt repository and verify with `sudo systemctl status docker` and the official `hello-world` image. Docker's docs list Ubuntu 24.04 Noble as supported: https://docs.docker.com/engine/install/ubuntu/.
- Once Docker is usable, run the already prepared ASKCOS CPU smoke wrapper. Reuse the extracted model archives; do not repeat downloads.
- SynthEx real-target planning is not possible without Gemini credentials and may incur paid API costs; do not make live calls until the user explicitly provides/authenticates and approves any cost.
