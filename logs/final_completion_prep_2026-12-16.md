# 최종 Skill·재현 준비 보완 작업 로그

Date: 2026-12-16 (Asia/Seoul). Work root only. No sibling data-mining project access/modification. No package install, user registration, account login, paid API, admin change, Solar Pro 4 call, or remote Git push this task.

## EPI Suite batch

- Added `skill/synthesis-report/scripts/run_epi_suite_batch.py` and input `skill/synthesis-report/inputs/epi_suite_route_materials.csv`.
- Command: `.venv/repro-pipeline/Scripts/python.exe skill/synthesis-report/scripts/run_epi_suite_batch.py --input skill/synthesis-report/inputs/epi_suite_route_materials.csv --output-dir results/epi_suite_route_materials --timeout 60 --retries 2`.
- Seven real requests: 4-(2-methoxyethyl)phenol, epichlorohydrin, Metoprolol glycidyl ether, isopropylamine, isopropanol, water, methanol. All returned HTTP 200 in a total ~6 seconds. API labels all estimates `ESTIMATED`, and `experimentalValues` empty; no estimates are represented as measurements.
- Added `validate_epi_batch.py`; command `...python.exe skill/synthesis-report/scripts/validate_epi_batch.py --input skill/synthesis-report/inputs/epi_suite_route_materials.csv --output-dir results/epi_suite_route_materials` -> 7/7 identity, status, SHA-256 and schema checks passed. It explicitly does not test scientific accuracy.
- Data plus comparisons/process interpretation: `results/epi_suite_route_materials/analysis.md`, `comparison.csv`, `validation.json`, seven per-compound raw/header/metadata files. Water estimate (MP 146.26°C, BP 439.86°C) and several amine/alcohol BP estimates strongly disagree with measured NIST values. Kept raw responses and marked EPI as screening-only. Phenol MP agrees roughly with supplier range; phenol BP comparison is invalid because TCI datum is at 3 mmHg, unlike EPI normal-BP estimate. Glycidyl intermediate same-form measured MP/BP not located; patent vacuum distillation conditions are not a normal boiling point.
- Literature sources are directly linked in the analysis: NIST Chemistry WebBook for epichlorohydrin, isopropylamine, isopropanol, methanol and water; Government of Canada epichlorohydrin assessment; TCI phenol specifications; US6252113B1 working example. No property value was inferred when form/pressure did not match.

## Skill / other-molecule audit

- `prepare_target.py` contained a wrong SynthEx clone folder spelling (`models/SynthEx`); actual clone is `models/synthex`. Corrected source path. Replaced broken Korean failure template with readable status text.
- Aspirin actual CPU run command (existing model env/assets, no re-download): `.venv/aizynthfinder/Scripts/python.exe skill/synthesis-report/scripts/run_aizynthfinder.py --smiles 'CC(=O)Oc1ccccc1C(=O)O' --output results/_workflow_smoke_aspirin/raw/aizynthfinder_actual.json --assets-dir .cache/model-assets/aizynthfinder --iteration-limit 50 --time-limit 30 --timeout-grace 15 --max-transforms 3 --return-first`.
- Result success in about 10 s: 2 routes; top route solved, one step, two precursors flagged stock. Score `0.9976287063411217` is a planner score, not yield/probability. Route class is `Unrecognized` and atom-balance/mechanism not independently reviewed, so no condition-model follow-on was run. Raw JSON, summary, status, runner log and model manifest are under `results/_workflow_smoke_aspirin/`; detailed log `logs/aspirin_generalization_aizynthfinder_2026-12-16.log`.
- Ran updated generic input workflow for Paracetamol with `.venv/repro-pipeline/Scripts/python.exe skill/synthesis-report/scripts/prepare_target.py --name Paracetamol --smiles 'CC(=O)Nc1ccc(O)cc1'`. Formula C8H9NO2, structure image and six source commit manifest succeeded; all six states remain `not_run`. This is input smoke only.
- Audited the checked-in `run_yieldbert.py`: its CLI and code are for the official Buchwald–Hartwig held-out benchmark, not arbitrary target predictions. `run_drfp_yield.py` can emit optional reactions against AZ split, but only diagnostic until scope is established. Added boundary to Skill.
- Audited `run_aizynthfinder.py`, `run_parrot_cpu.py`, ASKCOS WSL/Docker script and per-model lock files. Full target model metadata is in `results/metoprolol/model_versions.json`; six local source `HEAD` commits matched the recorded commits. Five clones were clean; SynthEx clone has a pre-existing untracked `results/` directory and was left untouched.
- End-to-end six-model inference in a fresh clone was not claimed. A second molecule has a real AiZynth route result and generic input manifests; full generic route→reviewed conditions→valid yield→Solar report pipeline is still incomplete.

## Professor reference and report readiness

- Re-read extracted professor example README, SKILL, raw results, postprocessors and report MD/DOCX/PDF. The example README says Propranolol outputs were classroom-run excerpts and the model runner code was not supplied; they remain reference-only.
- Original `reference/ai_synthesis_final_project_example.zip` is absent. Extracted copy has 31 files / 1,062,663 bytes. Read-only inventory/SHA-256 list is `logs/professor_reference_audit_2026-12-16.json`. Reference directory not changed.
- Replaced previous mojibake in project README, rubric and additional-analysis documents; added `report/final_skill_readiness_audit_2026-12-16.md` and prepared `report/solar_pro4_prompt.md` with explicit approval gate. Audit says evidence package prepared but report generation is not ready to execute here: no Solar callable integration, final PDF renderer, or actual final page count.
- DOCX/test fixture conversion remains previously validated; no final DOCX/PDF or final report prose was generated.

## Harness checks and failed attempts

- PowerShell `npm` and `opencode` `.ps1` shims were blocked by current execution policy; no policy changed. Invoked local Node CLIs and `opencode.cmd` instead.
- First Pi RPC inline here-string failed PowerShell syntax parsing; corrected by piping one JSON line into the local Pi CLI. `get_commands` returned `skill:synthesis-report` from `.agents/skills` forwarding entry.
- `opencode.cmd --version` reports 1.19.6; `debug skill` output contains canonical project Skill from `opencode.jsonc` `./skill` config. No provider login or model call.
- Feynman 0.5.85 doctor completed: Pi runtime OK, 1,693 supported model IDs, no authenticated providers/models/default; Pandoc missing; bash/Edge found. Skill-specific LLM invocation not verified.
- Initial runner `--help` probes from `.venv/repro-pipeline` failed imports (`yaml`, `pandas`, `sklearn` absent there). Re-ran each in its intended isolated env; AiZynthFinder, Yield-BERT and DRFP help commands succeeded. This confirmed environment separation; no packages were installed.
- A PowerShell `Get-Content -Raw -TotalCount` combination failed because those parameters are mutually exclusive. Read-only inspection only; no files were changed by the failed command.
- Console output using cp949 could not encode Unicode excerpts. Source files were read/written as UTF-8; project README and two audit docs containing literal `?` replacements were rewritten, and new progress/result records use UTF-8. No model input/output was modified to hide content.

## Remaining

- User completes official Discovery Studio registration/download/install if desired; then open prepared SDF and record actual version/actions. If setup requests administrator elevation, stop for authorization.
- Provider accounts/API credentials remain user-only steps for OpenCode/Pi/Feynman and live SynthEx; do not enter keys in repository or chat. No authenticated model comparison was executed.
- Solar Pro 4 must be available and explicitly authorized before final prose generation. After generation, run number check, create DOCX, provide an actual PDF renderer and validate <=20 pages. Final report is not ready to submit.

## Final pre-commit checks

- Ran `git diff --check`: no whitespace errors in changed tracked files; Git only reported configured LF-to-CRLF normalization warnings.
- Ran EPI validator once without required CLI options; it exited with argparse usage error and made no output changes. Correct command: `.venv/repro-pipeline/Scripts/python.exe skill/synthesis-report/scripts/validate_epi_batch.py --input skill/synthesis-report/inputs/epi_suite_route_materials.csv --output-dir results/epi_suite_route_materials`; succeeded 7/7.
- `py_compile` succeeded for `run_epi_suite_batch.py`, `validate_epi_batch.py`, and `prepare_target.py`.
- Confirmed `models/`, `reference/`, and `.venv/` are ignored by Git. Project source/docs/results only are in the planned commit.
- Confirmed changed Korean Markdown is valid UTF-8 by decoding and detecting Hangul; PowerShell console uses a legacy display encoding that renders UTF-8 Korean as mojibake, but bytes are preserved as UTF-8.
- No security scan hit was observed in new work for common API token/private-key patterns or user-specific absolute paths. Raw EPI responses contain public property estimates and no credentials.
- No push, Solar call, account registration, admin action, or package installation occurred.

- Local commit `693b7f0` was created. `origin/main` was not changed. Staged diff whitespace checker flagged two whitespace-only lines in the captured AiZynthFinder stdout (`precursors not in stock:` and a blank line); retained unchanged as raw run provenance.
