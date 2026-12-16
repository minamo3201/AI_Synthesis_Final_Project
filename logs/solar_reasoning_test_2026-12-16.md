# Solar Mini 4.5 high reasoning smoke test — 2026-12-16

## Authorization and scope

The user approved one Solar Mini 4.5 `high` test only. The test used the project synthesis Skill, Metoprolol identity/evidence and the six-claim JSON check. It was not a final report generation. No Solar Pro 4 request or other Mini reasoning level was run. No second judge model, model/tool execution, edit or automatic retry occurred.

## Attempt record

1. Local CLI syntax attempt: `opencode.cmd run --dir . --model upstage/solar-mini-4-5 --variant high --format json --file ... <prompt>` exited 1 in 3.02 seconds with `File not found` because OpenCode 1.19.6 treated the trailing positional prompt as another `--file` value. It emitted no `step_start` event, so API request count was zero. This local invocation failure is described in `mini45_high.run.json`; it did not contact Solar.
2. Corrected one-time invocation placed the prompt positional first, followed by explicit model/variant/options and the same 11 attachments. It completed successfully. No retry was issued.

## Effective settings and usage

- Provider/model: `upstage/solar-mini-4-5` (Solar Mini 4.5)
- OpenCode: 1.19.6
- Reasoning: explicitly selected `high` with `--variant high`; the project config has no model/reasoning default.
- Context/output settings: OpenCode catalog advertises maximum context 524,288 and output 131,072 tokens. These are catalog limits, not a per-request context or output budget field. The CLI exposes no per-run output cap.
- Actual request usage event: input 33,253; output 1,178; reasoning 6,951; total 41,382; cache read/write 0.
- OpenCode-reported cost: $0.0065769. Account balance and invoice were not inspected.
- Elapsed wall time: 28.93 s.
- Calls: one OpenCode model step and one inference request observed; zero tool-call events and zero retries observed. The local parser error above produced zero API requests. OpenCode did not expose a lower-level transport retry counter.
- Prompt hash and input attachment SHA-256 values are in `mini45_high.run.json`. Original Skill and test-plan input snapshots are preserved under `input_snapshot/` to keep future approved tests content-identical.

## Output validation

Raw OpenCode event stream: `mini45_high.jsonl`; stderr: `mini45_high.stderr.txt`; parsed response: `mini45_high.result.json`; validation: `mini45_high.validation.json`.

The response is a valid JSON object with the six required claim groups. The fixed 10-point rubric scored **10/10**. All eight source paths cited by the response exist. It correctly distinguishes the AiZynthFinder route score and condition ranks from yields; separates the US6252113B1 experimental yields/purities; marks SynthEx live inference not run and Yield-BERT/DRFP target predictions inapplicable; identifies the EPI water values as estimates with no experimental values in that response; and gives the patent conditions with units supported by the cited text. This score applies only to this short smoke task, not report quality or max-level comparison.

## Other work in this continuation

- Word COM test: `ExportAsFixedFormat` and `SaveAs2` had previously stalled for 30–40 seconds after opening the fixture and returning a page count. No matching Word application fault event was found in the queried application log window. The root cause remains unknown; a hidden/modal wait or export pipeline issue is only a hypothesis.
- Free renderer: the installed Microsoft Edge 159.0.4402.55 generated a PDF from a synthetic Markdown fixture via the new `md_to_edge_pdf.py` helper. The PDF was one page, contained one image, and text extraction preserved `° ± β → ₂ −`. The existing package validator passed the corresponding fixture DOCX (one image, one table) and PDF (one page, <=20). A nonfatal Edge plugin-pipe warning was emitted while an existing Edge process was open, but output completed; no user Edge window was stopped.
- LibreOffice remains uninstalled. Its official Windows requirements say administrator rights are needed; no installation or elevation was attempted. Official headless conversion syntax and the Edge fallback are documented in `SKILL.md`.
- Text decoding checks are recorded in `logs/utf8_audit_2026-12-16.json`. `PROGRESS.md` was restored from the intact pre-corruption history with the Aspirin inference line corrected from its run artifact. Korean content checks and BOM-aware UTF-8/UTF-16 text scanning passed; PowerShell display garbling was distinguished from actual file content using Unicode-escape inspection.

## Pending

Solar Pro 4 high/max and Solar Mini 4.5 max remain unrun and require separate approval. Do not start another model call until the user has reviewed this result. The final report, DOCX and PDF do not exist; final 20-page validation has not run.
