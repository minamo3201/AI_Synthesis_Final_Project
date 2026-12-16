# Project Instructions for AI Agents

## Mission

Complete the AI Synthesis Final Project in this repository. The project must provide reproducible, evidence-based synthesis-route, condition, and yield analyses; a usable Skill; execution code; tracked result artifacts; and a final Korean DOCX/PDF of at most 20 pages.

## Workspace safety

- Work only in this repository root: `AI_Synthesis_Final_Project`.
- Never read or modify the existing data-mining project in a sibling/parent directory.
- Preserve the six source clones under `models/`; do not edit upstream source files. Put adapters and project code under `skill/` or a new project-owned source directory.
- Preserve the professor ZIP original and its extracted reference copy. Never present its model outputs as this project's executions.
- Keep `models/`, `reference/`, environments, credentials, and large licensed weights/data out of Git. Track project-owned Skill/code, logs, raw predictions, figures, and final reports.

## Evidence and chemistry rules

- Record actual command, date, environment, source commit, checkpoint/data identity, input, output path, and exit status for every model attempt.
- Distinguish success, prediction failure, unavailable dependency/asset, and not run. Never invent or backfill results.
- Never describe planner scores, ranking scores, or condition scores as yields.
- Report a yield only when reaction class and input components are within the model's known training scope. Otherwise retain the raw value as a diagnostic and mark it inapplicable.
- Inspect route chemistry and source/stock assumptions; model suggestions are hypotheses, not experimental proof.
- The user confirmed Metoprolol as the final analysis target on 2026-12-16. Do not change it without user instruction.

## Workflow

1. Inspect Git, remote, files, prior logs, reference ZIP, and environment. Keep `PROJECT_PLAN.md` and `PROGRESS.md` current. Keep `logs/HACL_AI_verification_evidence.md` current with dated AI/tool use, prompts, outputs, validation, failures, user actions, and evidence paths. Keep `logs/HACL_AI_verification_draft.md` aligned with verified evidence; leave personal checkboxes, reflections, and signature for the user.
2. Build one isolated environment per model. Prefer CPU paths on this Intel Iris Xe machine. Do not install packages into system Python.
3. Before administrator/system changes/reboot, paid services, credentials/account login, large downloads/deletions, or unresolved blockers, stop for user confirmation. The exact prompt `skill/ 폴더의 지침에 따라 최종 보고서를 작성해 줘.` itself authorizes the currently active OpenCode Solar Pro 4 max session to produce and validate the final report. Do not request another approval or launch a separate Solar session. This does not authorize Codex to call Solar or any API. Free software/packages, official downloads up to 5 GB, CPU runs, local commits, and the requested security-checked GitHub push are authorized.
4. Implement thin adapters that call source repositories without altering them. Keep raw outputs immutable and normalize only in derived files.
5. Execute and validate one model at a time. Record errors and retries in `logs/`.
6. Metoprolol is the confirmed final analysis target; compare its route coverage, model applicability, and data support without changing the selected target.
7. Generate figures/tables from project execution data, never professor example data.
8. Add relevant work in meaningful local commits. The conditional GitHub push is authorized only after reviewing the exact file list/security scan and confirming repository write permission.
9. The final report prose must be generated directly by the active OpenCode `upstage/solar-pro4` session with reasoning `max`, using this Skill and project evidence. The exact prompt above is the user's approval for that session to write Markdown and run the local finalization tools without more approval, another OpenCode run, or another Solar/API call. Any no-Solar-API restriction here applies to Codex preparation/review, not the active Solar report-author session. Codex must not write or edit report prose. Archive the previous report first. If validation fails, Solar may correct its own draft using cited evidence and repeat local checks for at most two repair rounds; never invent evidence, edit source evidence, suppress failures, or loop indefinitely. If unresolved, stop and state the precise blocker.

## Required additional analysis

When feasible, investigate the same Skill under OpenCode, Pi, and Feynman harnesses; MOPAC calculations; EPI Suite BP/MP-based physical-state analysis; and Discovery Studio Visualizer 3D/substrate-accessibility analysis. Record tool/version/inputs/outputs and clearly mark unavailable, not run, or failed analyses. Do not claim installation/license availability without checking.

## User-confirmation gates

Ask only for: paid services/credentials/account login; administrator/system changes/reboot; large downloads/deletions; or unresolved blocking errors. The exact short report prompt authorizes the current Solar report-author session; do not ask for report approval again. The user authorized the security-checked GitHub push. Never ask again for already granted actions.

## Completion criteria

- Every required model has a versioned, reproducible execution path or a clearly documented blocker.
- Results distinguish model output from interpretation and yield applicability.
- Skill, code, logs, figures, reproducibility files, and final report are present and tracked; external clones/secrets/large data are excluded.
- Report is within 20 pages and generated by Solar Pro 4 through the Skill. Codex never calls Solar; the active OpenCode Solar session writes, saves, converts and validates the report after the short prompt without requesting further user input.
- Final Git status, ignore behavior, sensitive-data scan, and local commit history are reviewed. Conditional push is authorized after a successful security and write-access check.

## Final report generation ordering

- If a report prompt names no compound, use the target recorded in `skill/synthesis-report/inputs/solar_report_evidence_manifest.json` (currently Metoprolol). An explicit compound name overrides this default; never mix Metoprolol results into another target.
- The short request `skill/ 폴더의 지침에 따라 최종 보고서를 작성해 줘.` invokes the configured project Skill and is explicit report-generation approval. The active Solar Pro 4 max session must read the canonical Skill/target evidence, run the report-input preflight, author and save `report/metoprolol_final.md`, then execute the finalizer in this same OpenCode session. Do not ask the user to re-run, approve, or switch sessions.
- Never run `check_numbers.py` before the generated Markdown exists and is nonempty. After verifying the file, run `skill/synthesis-report/scripts/finalize_report.py`; it gates missing/empty reports, supplies required `--report` and `--dir` arguments, converts DOCX, renders PDF from the same Markdown, and validates the actual PDF page count and visuals.
- Local pipeline fixtures must remain in ignored `.cache/` and be labeled synthetic; never cite them as project results or place them in final submission paths.
- The active OpenCode Solar Pro 4 max session is the report author; the exact short prompt authorizes it to proceed. Codex is prohibited from calling Solar or writing report prose.

## Execution state update — 2026-12-16

- WSL Ubuntu 24.04 Docker 29.1.3 access was verified without sudo; ASKCOS README smoke and both Metoprolol condition requests completed as actual CPU inference. Preserve raw request/response/status/hash and runner/build/service/resource logs. The missing BuildKit `buildx` plugin was handled with a project-runner legacy-builder fallback; upstream clones remain unchanged.
- Parrot CSV continuation rows omit the reaction SMILES. The project evidence builder carries the last nonblank reaction label forward and includes all 15 ranks per reaction. Keep the source CSV immutable.
- The evidence builder verifies ASKCOS raw-response hashes and existing MOPAC completion/hash data. Patent experimental yields and model rank scores remain distinct.
- Historical checkpoint: Markdown→DOCX conversion was smoke-checked on a supporting analysis only. The current exact short prompt authorizes Solar report generation as described in the active instructions; it does not authorize other paid APIs/accounts.

## Final report audit update — 2026-12-16

- The user generated `report/metoprolol_final.md`, `.docx`, and `.pdf` with the minimum prompt in OpenCode Solar Pro 4 max. The PDF has 12 pages and passes the package validator (4 images, 21 tables, 178 paragraphs). This format result does not establish scientific correctness.
- A semantic audit found a material SMILES/name mismatch for `O=C(OO)c1cccc(Cl)c1`, stale statements that OpenCode inference/PDF rendering had not occurred, and missing direct official repository links for the six models. Do not represent the current report as submission-ready. Do not hand-edit Solar-authored prose; improve Skill/evidence and the active Solar report-author session must regenerate it under the current approved minimal prompt; do not ask the user to launch a separate session.
- `check_numbers.py` reports 183 missing numeric-presence matches among 235 occurrences. Trace values to source meaning, units, molecule and reaction step; do not override its failure or describe the checker as passed. See `logs/final_report_quality_audit_2026-12-16.md`.
- Keep `logs/HACL_AI_verification_evidence.md` and `logs/HACL_AI_verification_draft.md` current through final regeneration and validation. Leave personal details, self-assessment, confirmation and signature to the user.
- Current files, telemetry and submission status are documented in `README.md`, `PROGRESS.md`, `report/submission_file_index_2026-12-16.md`, and the final report quality audit.


## Pre-regeneration archive and audits

- Preserve every prior Solar-authored report version byte-for-byte under report/archive/<date>/ before a regeneration; keep SHA-256 and byte size in an archive manifest. Treat archived reports as HACL comparison artifacts, never as current scientific evidence or approved submission output.
- Require the canonical content audit and evidence-aware numeric audit before DOCX/PDF conversion. A failed or ambiguous claim audit must stop finalization; never suppress findings or force success. The numeric audit requires an evidence alias per factual numeric claim and checks value, measure/unit, material and stage context where present.
- Keep logs/HACL_AI_verification_evidence.md and logs/HACL_AI_verification_draft.md current for each report generation, audit failure, correction, fixture test and user action. Clearly distinguish fixture verification from actual submission verification.
