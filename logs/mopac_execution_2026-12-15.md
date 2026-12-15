# MOPAC installation and calculation log

Date: 2026-12-15 (Asia/Seoul)

## Availability and install

- Existing WSL tools: micromamba 2.10.0 at `/home/<wsl-user>/.local/bin/micromamba`; WSL Ubuntu 24.04.5; before work 7.1 GiB RAM available and C: 96 GiB free. No concurrent package/model job was found.
- Initial lookup tried the incorrect path `/home/<wsl-user>/bin/micromamba` and returned `No such file or directory`; corrected to the existing `~/.local/bin/micromamba` on PATH. No install state changed during the failed lookup.
- Official repository states prebuilt Linux releases and conda-forge installation (`conda install -c conda-forge mopac`): https://github.com/openmopac/MOPAC. Official installer docs explain the Linux binaries and relative shared library layout: https://openmopac.net/download/installer/.
- Availability command: `micromamba search -c conda-forge mopac`. Result: `mopac 23.2.6 he2a6e96_0`, package 2,126 KB, Apache-2.0, SHA-256 `97bb21ca1871c600c4afced507cfcec55da4f5467e8c1832fa93b36a6a41b347`.
- Dry-run command: `MAMBA_ROOT_PREFIX=/home/<wsl-user>/micromamba micromamba create --dry-run -y -p /home/<wsl-user>/envs/mopac_cpu -c conda-forge mopac=23.2.6`; resolved 9 packages, 13 MB total.
- Install command: `MAMBA_ROOT_PREFIX=/home/<wsl-user>/micromamba micromamba create -y -p /home/<wsl-user>/envs/mopac_cpu -c conda-forge mopac=23.2.6`; transaction completed and linked all 9 packages; package output retained in `logs/mopac_install_2026-12-15.log`. The PowerShell-embedded shell attempted to print an exit variable but PowerShell expanded it, leaving `INSTALL_EXIT=` blank. Package manager itself printed `Transaction finished`, and subsequent executable/version and actual calculations succeeded.
- No sudo, system install, reboot, login, or API was used.

## Input generation and calculation attempts

- RDKit input generator: `python .\\venv\\aizynthfinder\\Scripts\\python.exe skill\\synthesis-report\\scripts\\prepare_mopac_metoprolol_inputs.py` (Windows PowerShell equivalent: `& .\\.venv\\aizynthfinder\\Scripts\\python.exe skill\\synthesis-report\\scripts\\prepare_mopac_metoprolol_inputs.py`). It created five neutral explicit-H inputs, ETKDGv3 seed 20261215 then MMFF94s minimization, under `results/mopac_metoprolol/`.
- A first attempt to invoke MOPAC through a deeply quoted PowerShell inline command failed in Bash parsing (`unexpected EOF while looking for matching "`); no calculation ran in that attempt.
- While sanitizing logs for personal path data, this PowerShell version rejected `Set-Content -Encoding utf8NoBOM` as an invalid enum. The files were instead rewritten with .NET `UTF8Encoding(false)` and checked to contain no personal username/path.
- The corrected Metoprolol command ran `timeout --signal=INT --kill-after=15s 180s /home/<wsl-user>/envs/mopac_cpu/bin/mopac metoprolol.mop`, capturing `metoprolol.stdout.log`. The MOPAC process returned 0, `.out` says `* JOB ENDED NORMALLY *`, final gradient norm 0.09361. The wrapper then returned a nonzero status because a CR character from the PowerShell here-string reached its final `exit 0`; calculation output remains valid and independently checked.
- Remaining sequential command: for `4_2_methoxyethyl_phenol`, `epichlorohydrin`, `isopropylamine`, and `metoprolol_glycidyl_ether_intermediate`, each ran `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout --signal=INT --kill-after=15s 180s /home/<wsl-user>/envs/mopac_cpu/bin/mopac <name>.mop`; each printed exit 0 and normal MOPAC completion. Per-calculation `.stdout.log`, `.out`, `.arc` are retained.
- All methods: `PM7 PRECISE GNORM=0.1 THREADS=1`, neutral gas-phase molecules; runs strictly sequential. WSL memory afterward: 7.0 GiB free/available, 2.0 GiB swap unused. C: remained ~96 GiB free.
- Summary script `python skill\\synthesis-report\\scripts\\summarize_mopac_outputs.py` parsed all five outputs and verified normal-end markers, extracted Hf, gradient norm, HOMO/LUMO, dipole, and SHA-256 into `results/mopac_metoprolol/summary.json`.
- Before commit, secret-pattern scan found no API-key/token/password patterns; username/path scan was clean, no deliverable exceeded 5 MiB, and ignore checks confirmed `models/` and `.venv/` stay excluded while results/reports remain trackable. `git diff --cached --check` flagged trailing spaces and final blank lines emitted by MOPAC's raw `.out`/`.arc` files and console logs. Raw calculation outputs were preserved byte-for-byte; warnings are logged rather than altering original evidence. Local commit: `3215f1b`.

## Interpretation safeguards

- The calculated heats of formation have not been differenced: species have different compositions and the calculations do not model reaction stoichiometry, solvent, temperature, reagents, transition states, or kinetics.
- Do not treat HOMO/LUMO/dipole or optimized geometry as evidence of route success, reaction accessibility, boiling/melting point, experimental yield, or conditions.
- Report and exact figures are in `report/mopac_metoprolol_2026-12-15.md`; all raw and derived values are reproducible from the saved inputs and output files.
