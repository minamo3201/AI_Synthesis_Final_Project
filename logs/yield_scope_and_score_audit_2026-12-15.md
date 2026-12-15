# Yield scope, scoring audit, and Docker status log

Date: 2026-12-15 (Asia/Seoul)

## Docker/WSL status recheck

- Command executed from the project PowerShell: `wsl -d Ubuntu-24.04 -- bash -lc "command -v docker || true; docker version --format '{{.Server.Version}}' 2>&1 || true; systemctl is-active docker 2>&1 || true; free -h; df -h / /mnt/c; ps -eo pid,etime,stat,cmd | grep -E 'apt|docker|askcos|parrot|synthex|download' | grep -v grep || true"`
- Output: `docker: command not found`; `systemctl is-active docker` -> `inactive`; WSL RAM 7.6 GiB total / 7.1 GiB available, swap 2.0 GiB unused; `/mnt/c` has 96 GiB free. Process filter returned no apt/docker/model/download process.
- Result: Docker install and ASKCOS inference remain `not_run` due to sudo credentials not shared to this independent command. Prior `sudo -n -v` output was `sudo: a password is required`. No credential was requested, copied, or logged. Manual official Ubuntu apt installation commands were sent in the conversation; use them only in the authenticated Ubuntu terminal.
- Existing ASKCOS model archives and extracted files were not changed or re-downloaded. Existing smoke wrapper remains at `skill/synthesis-report/scripts/run_askcos_cpu_smoke.sh`.

## Yield scope audit attempts and outcome

- An initial PowerShell-quoted inline Python analysis failed before model/data analysis with a `NameError` caused by malformed quoting. No files or model data were changed by that failed command.
- First run of the new project scope-analysis script in the DRFP environment failed at import with `ModuleNotFoundError: No module named 'pandas'`. This was an audit helper dependency mistake, not a DRFP model failure. Instead of adding a package, the helper was changed to use stdlib `csv`, `gzip`, `pickle`, and `hashlib`, plus RDKit already present in the DRFP environment. The subsequent script run succeeded and wrote `results/yield_model_scope_assessment.json`.
- Audit evidence: official AZ source data SHA-256 `cb96e2434c2cf2ab90bd27723a7cf46fce95411256eed73f02a52faba443089d`; 750 rows, 706 satisfy all three specified SMARTS structural proxies. These proxies are not a formal reaction classifier. Split-0 encoded data SHA-256 `478a89e504dabe78cc4bc862a1efddb38b47d9bc51fb2f0b5ad342ba02552e50`; train array 525, validation sample 52 overlaps train, test 225. The saved benchmark runner fit 577 rows including the overlapping validation sample; this caveat is now documented.
- Candidate applicability: Lidocaine final-step aliphatic SN2 amination; Metoprolol step 2 phenol O-alkylation; Metoprolol step 3 epoxide opening. None matches the dominant aryl-halide/N-H-amine/aryl-C-N proxy. Yield-BERT's available checkpoint is Dreher–Doyle Buchwald–Hartwig HTE. Candidate yield inference was intentionally not run. This is scope-based non-applicability, not a model execution failure.
- No package installation, model-weight download, or candidate-yield inference occurred in this audit.

## Candidate/model evidence reused (no rerun)

- AiZynthFinder candidate route outputs and Parrot candidate conditions were read from existing `results/candidate_screening/` artifacts. Metoprolol downstream O-alkylation and epoxide-opening steps have the cited patent precedents and Parrot top-1 categories in the existing WSL execution log; the model's epichlorohydrin upstream proposal remains excluded/unverified. No final drug was selected.
- SynthEx Linux offline simulated demo and five checkpoint validations are already recorded in `logs/wsl_model_execution_2026-12-15.md`; this audit did not rerun them. It is not target inference. Live SynthEx needs Gemini API credentials and may incur cost, so it remains gated.
- Full rubric gap and current artifact map: `report/score_coverage_audit_2026-12-15.md`.

## Additional analysis availability audit (current findings)

- OpenCode: `opencode.cmd --version` -> 1.19.6; `opencode.ps1` is blocked by PowerShell execution policy, and no policy was changed. A same-Skill task was not run because the selected provider/authentication may call a paid API and no credentials/cost authorization is available.
- Pi, Feynman, MOPAC/MOPAC.exe, Discovery Studio/Visualizer, and EPA EPI Suite executables were not found on PATH or in the checked common install/registry locations. This is an availability check, not proof they cannot be installed.
- Official access research recorded previously: MOPAC is open-source (Apache-2.0) at https://openmopac.net/download/; EPA EPI Suite v4.11 is a Windows installer from https://www.epa.gov/tsca-screening-tools/download-epi-suitetm-estimation-program-interface-v411; BIOVIA Visualizer download requires a registration form at https://discover.3ds.com/discovery-studio-visualizer-download. No installer, registration, or calculation was performed.
- Additional analysis execution status: not run. See report for its rubric impact and remaining steps.
