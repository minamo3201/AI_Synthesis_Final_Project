# Solar Pro 4 final-report attempt failure record

Audit date: 2026-12-16. Source: local OpenCode session exports (`--sanitize` for saved review, with a filtered read of the exact tool metadata); no Solar request was made by the current audit.

## Confirmed failure sequence

1. OpenCode invoked the project `synthesis-report` Skill and read project evidence.
2. The report-input manifest command (`validate_report_inputs.py`) completed with tool exit 0. The user-observed run checked 61 paths. The later refreshed tracked audit checks 65 paths, with zero missing required files and zero errors. This checks availability/identity, not chemistry or generated-report existence.
3. The OpenCode session selected `upstage/solar-pro4` with variant `max` and ran the next report-checking step.
4. The Bash tool input contained `check_numbers.py` but omitted both required options `--report` and `--dir`. The tool metadata recorded exit 1 and an argparse usage/error response.
5. Session metadata reports zero files added/changed. `report/metoprolol_final.md`, `.docx`, and `.pdf` are absent. No DOCX conversion, Edge rendering, or final package/page-count validation occurred in that failed session.

The confirmed root cause is a model/orchestration command error: `check_numbers.py` was invoked without its mandatory report path and evidence directory. The script's required-argument contract worked as designed. The OpenCode Bash tool reported exit 1; a direct standalone Python argparse invocation without required flags returns exit 2. Do not conflate those two exit-code layers.

The private OpenCode export redacts user prompt text and the command text from safe saved copies. The filtered command audit confirmed the script name and absence of both flags without printing arbitrary command content or credentials. The available records do not establish whether the model had drafted complete report text in chat; they establish that it did not persist a project report file. No report content has been reconstructed.

## Usage recorded by OpenCode

| Report-related session | Model metadata | Input | Output | Reasoning | Reported cost | Session summary |
|---|---|---:|---:|---:|---:|---|
| `ses_d8274b221ffeohhs6RiPMdCMCr` | OpenCode 1.19.6, Upstage `solar-pro4`, variant `max` | 134,578 | 1,668 | 678 | $0.064155 | 0 files added/changed; this session contains the checker failure |
| `ses_d8276d5e2ffeKW40Fec7bpnYcm` | OpenCode 1.19.6, Upstage `solar-pro4`; variant not present in session metadata | 214,067 | 2,517 | 0 | $0.1444533 | 0 files added/changed; related report workflow, but no exact final-checker failure recorded in its Bash inputs |

Together these two report-related sessions show 348,645 input, 4,185 output, 678 reasoning tokens and provider-reported cost `$0.2086083`. This is an aggregate of two sessions, not a single call or a price quote. OpenCode metadata also listed cached reads; provider-reported cost is not an invoice. The current audit made zero Solar calls.

## Correction and verification

- `check_numbers.py` now checks that the report file and evidence directory exist after parsing arguments, then emits a clear argparse error instead of a traceback.
- New `finalize_report.py` gates absent/empty Markdown before invoking anything and always supplies `--report` and `--dir`. It then converts Markdown to DOCX, renders PDF from the same Markdown using Edge, validates DOCX visuals and measures actual PDF pages.
- A synthetic fixture suite verified: missing checker arguments produce argparse exit 2; missing Markdown exits before any downstream command or output; and a labeled non-submission fixture completes the entire pipeline to a one-page PDF. No actual report was created by the test.
- First fixture pass exposed a Windows console-encoding exception while the orchestrator printed child output. The runner now forces UTF-8 for child Python processes and escapes non-ASCII child logs safely. The fixture suite passed after this change.

Related artifacts: `logs/report_input_audit_2026-12-16.json`, `logs/HACL_AI_verification_evidence.md`, `skill/synthesis-report/scripts/check_numbers.py`, `skill/synthesis-report/scripts/finalize_report.py`, and `skill/synthesis-report/scripts/test_finalize_report_pipeline.py`.
