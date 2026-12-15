# Linux model-run preparation

Date: 2026-12-15 (Asia/Seoul)

## System gate

Windows 11 Home/build 26300 is confirmed; WSL is absent and optional-feature queries require elevation. No UAC window was opened while the user is away. WSL/Ubuntu install remains pending an elevated session. Hypervisor is active, but WMI firmware/SLAT flags conflict; do not alter BIOS settings without confirmation. If Windows asks to restart during WSL install, save project state and ask before restarting.

Docker Desktop's current requirements page lists Windows 11 Enterprise/Pro/Education and separately says Home is limited to Linux containers. Since Home does not appear in the listed WSL-backend editions, support is not established from the current matrix. Docker Engine's official Ubuntu instructions support Ubuntu 24.04 amd64; Microsoft documents systemd support in recent WSL and says current Ubuntu WSL installs use systemd. This suggests a Docker Engine-in-Ubuntu-WSL path is technically feasible, but upstream does not explicitly claim this combined deployment as a supported ASKCOS environment. Source links are in `report/wsl2_docker_install_preparation.md`.

## ASKCOS CPU smoke wrapper

Prepared `skill/synthesis-report/scripts/run_askcos_cpu_smoke.sh` without modifying the upstream clone. It:

- checks Docker daemon access, at least 4 GiB `MemAvailable`, at least 20 GiB free on Docker storage, and exact v1 plus FP-small v2 files referenced by ASKCOS source;
- refuses to overwrite an existing output, container name, or local image tag;
- builds from the existing official source with plain Docker progress, one cached retry and a one-hour per-attempt timeout;
- mounts the already-extracted model resource tree (no model re-download), starts a CPU image with 8 GiB RAM / 4 CPU limits on localhost only, polls `/health` for at most 15 minutes, monitors host/container memory every 15 seconds, then retries the official README v2-FP sample POST with bounded curl retries/timeouts;
- stores response, request, response SHA-256, status and build/service/resource logs under project deliverable paths and removes only the container it created.

The request is the public example in the ASKCOS README, saved at `skill/synthesis-report/inputs/askcos_readme_v2_fp_smoke.json`. This is a technical smoke input, not candidate chemistry. Initial shell syntax was checked with Git for Windows Bash `-n`; WSL execution was not attempted because Docker is absent.

After confirming this WSL reports 7.6 GiB total RAM, the wrapper was adjusted before first execution: it now reserves 2 GiB for the WSL kernel/daemon, caps the container at the lower of the remaining memory or 6 GiB, uses two CPUs, and stops the container if host MemAvailable falls below 2 GiB. The modified script passed `bash -n` inside Ubuntu WSL. This is a code check only; Docker build/service/inference remain unrun pending sudo-authenticated Docker Engine setup.

## Parrot CPU environment and runner

- Upstream `models/Parrot/envs_cpu.yaml` pins Python 3.7.15 and PyTorch 1.13.1 CPU but includes machine-specific `prefix: /workspace/miniconda3/envs/parrot_cpu_env`. The project-owned `skill/synthesis-report/environments/parrot-wsl-cpu.yaml` is a portable copy with only that absolute prefix directive removed; package specifications/channels are retained and the upstream source is unchanged.
- Parrot inference also reads the official USPTO label mapping file and the existing `Parrot_train_in_USPTO_Condition_enhance` checkpoint. Both sets of assets were checked locally and will be reused.
- `skill/synthesis-report/scripts/run_parrot_cpu.py` requires the Parrot Python interpreter, invokes upstream `inference.py` with `--gpu -1`, one worker and batch size one by default, skips if pre-run RAM is below 4 GiB or disk below 5 GiB, monitors RAM every 15 seconds and terminates below 2 GiB, streams output live into a log, emits start/failure/success/timeout status JSON, hashes input/config/output and enforces an external 30-minute timeout. It refuses output overwrite and blocks the generated candidate reaction file unless explicitly acknowledged as unreviewed.
- Runner Python syntax and `--help` were checked locally; actual Parrot inference was not run.

## Review-only condition inputs

`skill/synthesis-report/scripts/prepare_condition_inputs.py` converted the three saved top AiZynthFinder trees into five forward reaction-SMILES inputs in precursor-to-target order. RDKit accepted all five strings. They are explicitly marked review-only because all source template classes are `0.0 Unrecognized`; they were not sent to ASKCOS/Parrot and must be chemically reviewed before any candidate condition call. Outputs are `results/candidate_screening/condition_inputs_review_only.{json,csv,txt}`.

## Checks completed / not completed

- Python compile/CLI-help: Parrot wrapper and candidate preparation/summarization scripts succeeded under the local Python 3.12 AiZynthFinder environment. `run_parrot_cpu.py --help` does not import or run Parrot model dependencies.
- Shell parse: ASKCOS runner passed `bash -n`.
- ASKCOS FP-small required asset paths: all five expected files referenced by the pinned source config exist in the extracted v2 tree; v1 model/config files also exist.
- Not run: WSL, Ubuntu initialization, Docker Engine/Desktop, ASKCOS image build/service/API, Parrot environment creation/inference, and SynthEx Linux offline demo.
- No Linux package install was attempted; no extra assets were downloaded; no user data or sibling data-mining project was accessed.
