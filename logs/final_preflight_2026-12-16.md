# Final preflight record — 2026-12-16

## Scope and safety

- Workspace verified: the project root is the named `AI_Synthesis_Final_Project` repository.
- No Solar Pro 4 or Solar Mini 4.5 API request was sent. No external model, account, credentials, package or admin setting was changed.
- No final report prose was generated. After security checks, local commit `387f0d3` was pushed to the already authorized origin; local and remote SHA matched. A subsequent plan-only attachment-list correction is recorded in the next commit.
- Reference archive: original ZIP is absent under the project; extracted copy was left untouched.

## Encoding repairs and checks

- `PROGRESS.md` literal-question-mark corruption was reconstructed from intact commit `8f4fe12` plus facts checked against logs and result artifacts. Aspirin AiZynthFinder's actual CPU smoke was retained as such; Paracetamol is input preparation only.
- `report/example_analysis_and_environment_plan.md` had a ZIP path placeholder and a mojibake title. The title was restored from the known Korean title in the file's prior content; the ZIP location is now stated as unverified, without guessing.
- `results/metoprolol/failures.md` had a question-mark heading and mangled `Buchwald-Hartwig`; the heading is now neutral ASCII and chemistry term is restored.
- The UTF-8 audit detected a UTF-16LE BOM log. It read the log by BOM without modifying the raw execution log.
- Command: `.venv/repro-pipeline/Scripts/python.exe -m py_compile skill/synthesis-report/scripts/audit_text_encoding.py skill/synthesis-report/scripts/validate_report_inputs.py` — passed.
- Command: `.venv/repro-pipeline/Scripts/python.exe skill/synthesis-report/scripts/audit_text_encoding.py --output logs/utf8_audit_2026-12-16.json` — passed: 254 text files, zero invalid decodes, zero U+FFFD, zero runs of 3+ literal `?`. Audit includes encoding/hash per file. It does not claim UTF-8-only: BOM-marked UTF-16 logs are reported and decoded losslessly.
- Command: `.venv/repro-pipeline/Scripts/python.exe skill/synthesis-report/scripts/validate_report_inputs.py --output logs/report_input_audit_2026-12-16.json` — passed: Metoprolol identity consistent, 44 evidence paths present, zero missing required evidence. This is availability/identity checking only, not scientific validation.
- Expected final report artifacts are currently absent: `report/metoprolol_final.md`, `.docx`, `.pdf`.

## Word and PDF conversion

- Microsoft Word exists at `C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE`; Office Click-to-Run version 16.0.20625.20206 x64.
- A project-owned test DOCX opened through Word COM, returned one page, and retained one embedded structure image, one table, and tested symbols `°`, `±`, `β`, `→`, `H₂O`, `−` in the DOCX source/package check.
- Word `ExportAsFixedFormat` and `SaveAs2(..., 17)` each timed out after 30–40 seconds; no PDF was created. Test-created Word processes were stopped. This is a conversion failure, not a successful PDF check.
- LibreOffice is not installed. Available installer is MSI and may need administrator elevation; it was not installed. No administrator work was attempted.
- Existing `validate_report_package.py` checks DOCX contents and actual PDF page count <=20. It must run on a real final DOCX/PDF pair; no final-page-count result exists.

## OpenCode Solar catalog/settings verified locally

- `opencode.cmd --version`: 1.19.6.
- `opencode.cmd models upstage --verbose`: `upstage/solar-pro4` and `upstage/solar-mini-4-5` each advertise context 524,288 and output ceiling 131,072. Variants: `none`, `minimal`, `low`, `medium`, `high`, `xhigh`, `max`.
- `opencode.jsonc` registers local `./skill`, but sets neither model default nor reasoning default. No change was made; use per-call `--model` and `--variant`.
- `opencode.cmd run --help` supports `--model`, `--variant`, `--file`, `--format json`, but no per-run output-token cap. Catalog maximum is not a promise that every request can consume that amount; input+output must fit the context.
- OpenCode local auth listing indicated Upstage configured; credential validity, quota and balance were not inspected. No credentials were read.
- Official Upstage documentation says omitted effort defaults to reasoning OFF for both requested models; `none`/`minimal` turn it off; `low`, `medium`, `high`, `xhigh`, `max` turn it on. Reasoning tokens consume output budget. Sources: https://console.upstage.ai/api/responses ; https://console.upstage.ai/docs/capabilities/generate/reasoning ; https://console.upstage.ai/ko/docs/models/compare/generative-intelligence . OpenCode variant-per-run behavior: https://opencode.ai/docs/models .
- Local `models.dev`-backed catalog shows different prices from some current Upstage pages. Cost estimate in the comparison plan therefore uses the OpenCode catalog only and is indicative, not an invoice quote.

## Solar reasoning test preparation

- `report/solar_reasoning_comparison_plan.md` specifies four sequential calls (Pro4 high/max, Mini4.5 high/max), identical nine evidence attachments, identical JSON-only smoke task, 10-item rubric, and telemetry. No final report is part of the test.
- Expected file reading is around 55–65 KB of selected text, estimated 15k–35k input tokens per call including uncertain OpenCode framing. Four calls: estimated 60k–140k input tokens; around $0.02–$0.07 at local catalog rates for 2k–10k generated+reasoning tokens per run.
- Upper scenario if each response nears 131,072 output tokens: approx. $0.42 output + estimated input, rounded to $0.45 total. This is NOT a hard cap: CLI exposes no output cap, price/tier/cache/overhead can differ, and all output budget may be consumed by reasoning. Do not run under a strict budget until a supported cap is verified.
- Exact variants are prepared, but the test remains unapproved/unexecuted. A four-cell test is necessary to compare both models at both levels. No automatic retries, no second judge model, no report drafting.

## Readiness decision

- Solar test environment: **PREPARED, WAITING FOR USER APPROVAL**. No API call until user explicitly approves the estimated usage and its uncapped upper-risk condition.
- Final report generation/submission: **NOT READY**. Evidence files are available, but no final report exists and Word PDF export has not completed; the <=20-page check is therefore unperformed.

> Historical preflight for the reasoning comparison only. Its user-approval gate does not apply to the later final-report request: the exact short prompt authorizes the current OpenCode Solar Pro 4 max report-author session. No additional comparison test or separate Solar call is authorized.
