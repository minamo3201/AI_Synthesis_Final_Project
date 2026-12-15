# Continuation log — Metoprolol final analysis preparation

Date: 2026-12-16 (Asia/Seoul). Work root only: `<PROJECT_ROOT>`. The sibling data-mining project was not accessed. All model runs here re-used prior outputs unless stated. Solar Pro 4, paid API, registration, admin changes, and reboot were not used.

## Final target and existing evidence

- User instruction confirmed Metoprolol free base (SMILES without stereochemistry). Input preparation command: `python skill/synthesis-report/scripts/prepare_target.py --name Metoprolol --smiles 'COCCc1ccc(OCC(O)CNC(C)C)cc1'`. Result: RDKit canonical SMILES preserved; formula C15H25NO3; MW 267.369 g/mol; output `results/metoprolol/input.json` and structure PNG. Existing result files were not overwritten.
- Existing AiZynthFinder summary reused: `results/candidate_screening/metoprolol/aizynthfinder_summary.json`; 4 route outputs, top route 3 steps, 4/4 leaf stock flags, `Unrecognized` reaction classes. Route score is not yield.
- Existing ASKCOS responses and Parrot CPU candidate CSV re-used, no repeated inference. `build_metoprolol_evidence.py` subsequently revalidated two ASKCOS response hashes/status and 5 MOPAC `.out` hashes/completion/gradient values; 7 checks passed.
- Existing patent values were checked against [US6252113B1](https://patents.google.com/patent/US6252113B1/en), working example paragraphs: intermediate step ~80% theory/98% GC, metoprolol base ~95% theory/96% purity. Conditions in the supporting report were reconciled to the patent text.

## EPI Suite official web beta run

- EPA page checked: the downloadable v4.11 currently has a technical-difficulties notice and EPA points users to EPI Suite Web beta 1.0.
- Service inspected through `curl.exe -L --max-time 20 -s https://episuite.dev/api`. It returned OpenAPI metadata `1.1.0`, `x-epi-status=degraded`, request handling unhealthy, but `estimationAvailable=true`. Sanitized status saved to `results/epi_suite_metoprolol/service_info.json`. Site JavaScript inspection showed `/api/submit` uses the local/first-party official service; no unrelated host was called.
- Actual model command: `curl.exe -L --max-time 120 --retry 2 --retry-delay 2 "https://episuite.dev/api/submit?smiles=COCCc1ccc(OCC(O)CNC(C)C)cc1&modules=physicalProperties&chemicalName=Metoprolol"`. Result HTTP 200, 3,654 bytes, ~0.76 seconds. The response includes MPBPWIN v1.44. SHA256 `7fbfb93332293430a7941ed4080895820c39aa5efaefba3f16c5a8996635adfe` (hex uppercase/lowercase equivalent). Raw file: `results/epi_suite_metoprolol/raw_response.json`; raw HTTP headers and metadata are beside it.
- Structured selected estimates: MP 116.1546402 °C, BP 362.4402161 °C; vapor pressure 2.8772183e-7 mmHg at 25 °C. The MP module also reports adapted Joback 152.5300293 °C, Gold/Ogle 97.9669495 °C, and mean 125.2485046 °C. Stored together without substituting one for another. Because the selected MP estimate is above 25 °C, the neutral molecule is model-implied likely solid at 25 °C; this is an inference from the estimate, not a measured state. These are predictions for the neutral free-base SMILES, not measured values/salt/polymorph properties. Service degraded warning remains visible. A new offline validator cross-checks response hash and metadata; all eight checks passed.
- No API key, login, fee, or personal data was used.

## Discovery Studio check and MOPAC geometry reuse

- Official Visualizer download page was opened and states a download registration form is needed. No form was submitted; no download/installation/modeling was claimed.
- Existing source geometry `results/mopac_metoprolol/metoprolol.out` was parsed only for its last Cartesian block. First parser version captured only 43 atoms because the table header consumed the first row; correction parsed line groups and found 44 atoms. A second attempt matched an unrelated later coordinate block (69 rows); corrected stateful parsing to retain the longest contiguous Cartesian table. A direct SMILES order mismatch was fixed by using the atom ordering recorded by the original MOPAC input (`CC(C)NCC(COC1=CC=C(C=C1)CCOC)O`); formula/connectivity are Metoprolol. Final result: 44 atoms, 19 heavy atoms, SDF and 3D PNG under `results/metoprolol/figures/`. No MOPAC job was rerun. Visual check showed a legible 3D conformer. It is not a crystal structure or a substrate-accessibility metric.

## Pi / Feynman / OpenCode checks

- Installed locally under ignored `.venv/harnesses` (not global): `npm.cmd --prefix .venv/harnesses install --no-audit --no-fund @mariozechner/pi-coding-agent@0.73.1 @companion-ai/feynman@0.5.85`. Node `v26.13.0`, npm `11.20.0`; direct Pi package `0.73.1`; Feynman `0.5.85`; Feynman peer runtime is `@earendil-works/pi-coding-agent 1.10.0`.
- `pi --help` shows no configured model and advises provider login; no login was done. Pi RPC command `get_commands` returned `skill:synthesis-report` and the forwarding entry path. An initial invocation with newer Pi flags `--no-mcp --agent-dir` failed because Pi 0.73.1 does not recognize those options. Resolved by setting `PI_CODING_AGENT_DIR=.agents` and invoking `node .../@mariozechner/pi-coding-agent/dist/cli.js --mode rpc --no-session --no-tools`; `PI_OFFLINE=1`. Skill discovery passed without tools/session/provider.
- Feynman `--version` -> 0.5.85. `FEYNMAN_TELEMETRY=off`, `DO_NOT_TRACK=1`, project-local `FEYNMAN_HOME=.venv/harnesses/feynman-home`; `feynman doctor` -> Pi runtime OK, no authenticated providers/models/default, account auth missing, Pandoc missing. No setup/login/model call.
- Feynman/Pi created 2-byte local `.agents/auth.json` and `.agents/models-store.json`; content was not inspected. `.gitignore` now excludes both paths by pattern and `git check-ignore` confirmed.
- OpenCode 1.19.6 `debug skill` lists canonical path. No model configured; same-skill LLM inference not run in any harness.
- Created a tracked npm manifest and 236 KB lock for reproducibility at `skill/synthesis-report/environments/harnesses/`. `npm install --package-lock-only` succeeded but emitted warnings for unapproved lifecycle scripts; no lifecycle scripts were run in that lock-only step.

## Generic input, clean environment, report validator

- Pinned clean environment file: `skill/synthesis-report/environments/evidence-pipeline-windows-cpu.lock.txt` (NumPy 1.26.4, Pillow 12.3.0, Matplotlib 3.11.2, RDKit 2023.09.6). New `.venv/repro-pipeline`, Python 3.12.10. Install command: `python -m pip install -r skill/synthesis-report/environments/evidence-pipeline-windows-cpu.lock.txt`; `pip check` -> no broken requirements.
- Generic intake smoke (not a model inference): `prepare_target.py --name Aspirin --smiles 'CC(=O)Oc1ccccc1C(=O)O' --output results/_workflow_smoke_aspirin`. Validated formula C9H8O4; output explicitly documents all models `not_run`.
- Clean-env Metoprolol evidence rebuild: `python skill/synthesis-report/scripts/build_metoprolol_evidence.py` -> success, two reactions, 7 evidence checks. Existing source output hashes passed. Existing MOPAC geometry export script then passed in same environment. No scientific inference repeated.
- Report environment updated with `pypdf==7.1.1` and pinned via `environments/report-docx-windows.lock.txt`. Supporting Markdown converted by `md_to_docx.py`; checker found DOCX valid, 1 table, 2 images. `validate_report_package.py` passed 1-page fixture and rejected 21-page fixture with `20` max. These docs/PDFs are synthetic/supporting tests under ignored `.venv/`, not final report. No PDF renderer (LibreOffice/Word) was found; actual final PDF/page count remains pending.

## Errors, outcomes, and remaining

- Fixed tool command compatibility: old Pi CLI did not accept `--no-mcp`/`--agent-dir`; used environment-based agent directory plus supported RPC options.
- Fixed MOPAC coordinate extraction issues as detailed above. No raw model/MOPAC sources were modified.
- `README.md`, `AGENTS.md`, `PROJECT_PLAN.md`, `PROGRESS.md`, Skill, additional analysis, rubric audit, and model evidence/index files have been updated.
- Remaining: final DOCX/PDF only after Solar Pro 4 authorization/availability; registration-gated Discovery Studio, no-provider harness inference, SynthEx paid/credential path remain not run. Conditional GitHub push follows the security and write-access audit; no credentials should be printed or collected.

## Pre-push privacy review

- Review of the full `origin/main...HEAD` change set found user home paths embedded in historical Parrot/SynthEx logs, two status files, the current continuation note, and two WSL runner constants. Credential-pattern scan found no keys/tokens/private-key blocks. Replaced home paths with `<WSL_HOME>` / `<PROJECT_ROOT>` and made the two runner scripts derive the repository root from `BASH_SOURCE[0]`. No calculation outputs or model inputs changed. Re-scan and Git diff check required before push.

## Conditional GitHub push and post-push audit

- Security scan of `git diff --name-only origin/main...HEAD`: 166 files, 1,377,740 bytes total; largest file 236,495 bytes. No external clone/reference/environment/weight/data path matches; no credential/private-key matches; no personal path/user-name matches.
- `git push --dry-run origin main` succeeded. Actual `git push origin main` succeeded; remote main was queried with `git ls-remote` and matched local HEAD `60c2c18085a11ca8e50e1c4128993f34306b45dd`.
- `git diff --check origin/main...HEAD` reported whitespace/blank-EOF in preserved raw MOPAC outputs and terminal progress bars from logs. These evidence files were not rewritten to silence formatting warnings. No credential or size issue was found.
- Updated `PROJECT_PLAN.md` and `PROGRESS.md` after push to replace prior mojibake and record the verified state. Documentation commit `981807d5d3faa847cc28c28cebe32f5a9884adf5` passed a 3-file security scan (19,416 bytes; no large files, forbidden paths, credentials, or personal paths), passed `git diff --check`, and was pushed. `git ls-remote` confirmed its SHA equals remote `main`.
- Final status wording is being adjusted to reflect that the post-push record commit itself is complete; the final documentation commit will be scanned and synchronized as well.
