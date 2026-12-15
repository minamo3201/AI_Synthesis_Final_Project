# 2026-12-16 continuation: Docker, evidence comparison, figures, feasibility

## WSL Docker verification

- Fresh WSL invocation: `wsl.exe -d Ubuntu-24.04 -- bash -c 'id; systemctl is-active docker; docker run --rm hello-world'`.
- Result: the WSL user has supplementary Docker group GID 108; Docker service `active`; client/server 29.1.3; no-sudo hello-world exit 0. No admin prompt or reboot.
- Sequential end-state checks: `docker ps -a` has no running/stopped containers; existing `local/context_recommender:1.0-cpu-d3422bf` image retained (reported 4.65 GB disk usage); WSL total RAM 7.6 GiB, available 7.0 GiB, swap used 328 KiB/2 GiB; Windows C: free 89 GB. No source data removed.

## ASKCOS retries and CPU inference

- Source repository: `models/context_recommender`, commit `d3422bf7681d6dd62abec214ac2ddbb319d6031f`; local Docker image ID `sha256:acb68cde31f908f4c687597ee2208634d11e43a40a737eeb96360def3322b7e0`.
- Initial runner attempt recorded `failed` (`exit_code_7`) because BuildKit requested a missing/broken buildx plugin in this Ubuntu `docker.io` install. The runner was improved to use Docker's legacy builder when `docker buildx version` is unavailable. Docker image then built successfully. No upstream source file was modified and no package installed.
- Docker build emitted pinned dependency compatibility warnings (SciPy/NumPy, cryptography/typing-extensions, TensorBoard/protobuf); despite those warnings the API health endpoint and actual predictions succeeded. Runtime also emitted a SciPy/NumPy warning. These compatibility warnings remain a limitation; no package pin was changed.
- Successful existing README smoke: `status_20261215_144252_8199.json`, HTTP health and inference succeeded, 10 output entries.
- Metoprolol step 2 (phenol + epichlorohydrin → glycidyl ether): successful HTTP inference, 10 entries, response SHA-256 `55c1f18f96b3fef4457cd18f4098723ca7de94e116290dcf26f1c370fa7140e4`; top recommendation includes water and sodium hydroxide. Raw request/response/status and container/resource logs are retained under `results/model_smoke_tests/askcos/` and `logs/`.
- Metoprolol step 3 (glycidyl ether + isopropylamine → Metoprolol): successful HTTP inference, 10 entries, response SHA-256 `1a41352684da3aa659bd772a06a0286066a435fac27715489b4a2040a41ad51c`; top choice has no extra agent. Raw files are retained alongside step 2.
- Important distinction: ASKCOS scores are ranked condition scores, not yields. Its returned temperature unit and quantity units could not be confirmed from the saved API response, so they are preserved as raw numbers with units `unknown`.
- Each candidate inference was sequential, with Docker limits in the runner, readiness/request timeout, periodic resource sampling, response hashing, and automatic container cleanup. The source model weights/cache were reused. No service container remains.
- Before committing, Docker console log line endings and terminal-only trailing padding/control-carriage returns were normalized for readable diffs; all substantive console messages are retained. Immutable model request/response JSON and its SHA-256 values were not changed.

## Analysis pipeline and errors resolved

- New reproducible builder: `skill/synthesis-report/scripts/build_metoprolol_evidence.py`.
- Command: `& .\\.venv\\aizynthfinder\\Scripts\\python.exe skill\\synthesis-report\\scripts\\build_metoprolol_evidence.py` (Windows CPython 3.12.10; NumPy 1.26.4, Pillow 12.3.0, RDKit 2023.09.6, Matplotlib 3.11.2).
- The builder validates the two ASKCOS response hashes/statuses and five MOPAC raw output hashes/completion markers/gradient norms, then produces an ASKCOS–Parrot–patent CSV, MOPAC descriptors plot, two-step chemical structure route drawing, and supporting Korean comparison note. Final prose has not been drafted; Solar Pro 4 remains unused.
- Resolved analysis errors: PowerShell quoting broke two exploratory nested `bash -c/python -c` strings (no execution/data mutation); Python script initially searched the ASKCOS run label `step2_o_alkylation` directly, while raw files are `metoprolol_step2_*`; explicit mapping fixed it. A log-inspection one-liner omitted `import os`; harmless inspection failure. A Windows `opencode.ps1` invocation was blocked by execution policy; using installed `opencode.cmd` worked without changing policy. A package version print probe had malformed concatenation and failed; rerun with comma-separated values succeeded. These were diagnostic/tooling errors, not model failures.
- During Parrot comparison, the first parser pass counted only one row because its CSV leaves reaction SMILES blank on continuation rows. A verification pass found 45 rows/4 populated reaction groups, 15 ranked rows per candidate; the parser now carries each reaction label forward and the generated comparison records all 15 Parrot ranks. An additional inspection one-liner had a missing closing parenthesis and did not execute; it was rerun with a short stdin script. The data were not modified.
- The existing Markdown→DOCX converter initially reported missing `python-docx` in the AiZynthFinder environment. A dedicated ignored `.venv/report-docx` was built with pinned `python-docx==1.2.0`, `lxml==6.2.1`, `typing_extensions==4.16.0`. A non-final supporting-analysis document converted and reopened successfully (24 paragraphs, 1 table, 2 images). Its temporary DOCX was removed after verification. `soffice`/LibreOffice is absent, so PDF rendering/page-count validation remains unavailable; the final report was not generated.

## Evidence artifacts

- `report/metoprolol_model_patent_comparison_2026-12-16.md`
- `results/candidate_screening/metoprolol_model_patent_condition_comparison.csv`
- `results/candidate_screening/metoprolol_evidence_validation.json`
- `results/candidate_screening/figures/metoprolol_two_step_route.png`
- `results/candidate_screening/figures/mopac_pm7_descriptors.png`
- `report/additional_analyses_and_harness_review_2026-12-16.md`
- `report/score_coverage_audit_2026-12-16.md`

## SynthEx, EPI Suite, Discovery Studio, harnesses

- SynthEx has no key in use. Default Gemini 3.1 Pro Preview API model has no free API tier on the official current price page; paid request was not made. Offline demo is simulated, not target inference. See the additional-analysis report and source-code config.
- EPA currently flags issues with downloadable EPI Suite 4.11 and directs users to web beta 1.0. No online execution was performed. BIOVIA free Visualizer requires a registration form; no personal data/login used. Its free viewing ability does not establish a substrate accessibility protocol. No Discovery Studio Simulation was accessed.
- OpenCode 1.19.6 is present. Project skill directory was added to `opencode.jsonc`; `opencode debug skill` lists `synthesis-report` from canonical `skill/synthesis-report/SKILL.md` without calling a model. Pi and Feynman CLI are absent; a `.agents/skills/synthesis-report/SKILL.md` forwarding entry was added for standards-based discovery, but runtime harness runs remain unverified.

## Git

- Starting HEAD: `af4041b` (`main`); `origin` points at the previously authorized GitHub repository. The 46-file project update was committed locally after the staged-file/security scan. Post-commit status is clean. No push was performed.
- Existing upstream model clones, reference archive, environments, and weights were left untouched. Data-mining project was not accessed.
