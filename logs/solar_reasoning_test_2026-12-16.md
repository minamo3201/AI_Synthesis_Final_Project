# Solar reasoning comparison and PDF renderer validation ? 2026-12-16

## Approved Solar Pro 4 high call

- Exact model: `upstage/solar-pro4`; OpenCode 1.19.6; explicit `--variant high`; catalog context/output limits 524,288/131,072 tokens. Project configuration has no default variant. OpenCode did not expose a separate per-request context cap; no per-call output cap was configured, and the CLI exposes no per-run output-cap option. Catalog maxima are not per-call guarantees.
- One approved CLI invocation completed in 52.7359 seconds, exit code 0. One `step_start` and one `step_finish` were observed; no tool event, retry event, authentication error, quota error or abnormal token use. Provider transport retry telemetry is not exposed by this event stream. No automatic retry or judge-model call occurred.
- Usage: 33,271 input, 531 output, 4,348 reasoning, 38,150 total; cache read/write 0; OpenCode-reported cost $0.0158361. Observed inference-step/request count: one.
- Identical comparison inputs: 69,242 attachment bytes, all 11 file contents matched the frozen Mini high packet; prompt SHA-256 `7ab358197e6d39d8401bd440fab47edcb4f8c1f426558ff16b6eaacb799bfbb3`.
- Manual fixed-rubric result: 9/10. Evidence paths existed; JSON-only task/no-tool compliance, actual AiZynth target inference versus ranking score, patent step yields/purities, condition ranks not being yields, not-run/applicability statuses, EPI values labeled as estimates, and patent condition ranges/units passed. One item failed: it marked SynthEx live inference not run but omitted that the offline demo is simulated and distinct from live target inference. No separate judge model was called. See raw JSONL, parsed JSON, run record and validation JSON in `logs/solar_reasoning_comparison_2026-12-16/`.

## Comparison with Solar Mini 4.5 high

| Metric | Mini 4.5 high | Pro 4 high |
|---|---:|---:|
| Model ID | `upstage/solar-mini-4-5` | `upstage/solar-pro4` |
| Catalog context/output | 524,288 / 131,072 | 524,288 / 131,072 |
| Input tokens | 33,253 | 33,271 |
| Output tokens | 1,178 | 531 |
| Reasoning tokens | 6,951 | 4,348 |
| Total tokens | 41,382 | 38,150 |
| Reported cost | $0.0065769 | $0.0158361 |
| Elapsed | 28.9345 s | 52.7359 s |
| Manual score | 10/10 | 9/10 |
| Observed model steps | 1 | 1 |

On these two single small-task runs, Pro used 5,773 fewer total tokens and 2,603 fewer reasoning tokens, but also produced 647 fewer output tokens and lost one rubric point. Pro's reported cost was approximately 2.41 times Mini's; runtime was approximately 1.82 times Mini's. This is not enough evidence to generalize model quality or select high for the final report. The professor's max baseline remains untested; both max calls await separate user approval. No final report was generated.

## Edge headless PDF fixtures

- Renderer: installed Microsoft Edge 159 headless through `skill/synthesis-report/scripts/md_to_edge_pdf.py`; DOCX creation via `md_to_docx.py`; package/page validation via `validate_report_package.py --max-pages 20 --require-visuals`.
- Multipage fixture: four tables and structure image in DOCX; Edge PDF had 5 pages and 5 embedded image instances. All four section markers survived; code points for ?, ?, ?, ?, ?, ?, ?, ? were present in extracted PDF text. The package validator passed.
- Boundary fixture: DOCX had a table and structure image; rendered PDF had exactly 21 pages. The validator exited 1 with `PDF exceeds page limit: 21>20` (visual/table requirements passed), demonstrating the limit check works.
- Edge emitted a non-fatal `plugin_browser_pipe` collision warning while another process may own the pipe; both PDFs were written stably and validated. The existing Word COM export timeout's root cause remains unknown. LibreOffice is still not installed.
- Reproducible synthetic Markdown inputs are tracked in `logs/pdf_fixtures/`; generated DOCX/PDF outputs are under ignored `.cache/docx-pdf-preflight/`. No submission DOCX/PDF was generated. Exact commands and counts are in `logs/pdf_fixture_validation_2026-12-16.json`.

## Final local checks

- Encoding audit: 274 text files scanned, 0 invalid UTF-8 files, 0 replacement characters and 0 suspicious question-mark runs (`logs/utf8_audit_reasoning_comparison_2026-12-16.json`).
- Report input preflight: Metoprolol identity and all 44 required evidence paths passed; final Markdown/DOCX/PDF are correctly still absent (`logs/report_input_audit_reasoning_comparison_2026-12-16.json`).

## Status and next gates

- Completed: Mini high and Pro high one-call comparison; multi-page PDF and 21-page rejection tests; docs and Skill updated.
- Pending: Pro max and Mini max each require separate approval. Do not batch. Do not generate the final report yet. Use professor's max baseline when authorized and do not claim final DOCX/PDF page-count validation until the actual report pair is rendered and checked.
