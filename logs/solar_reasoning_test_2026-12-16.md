# Solar reasoning comparison and PDF renderer validation - 2026-12-16

## Fixed comparison setup

- The three completed cells used one fixed short six-claim JSON task, the same frozen Skill and comparison-plan snapshots, the same Metoprolol input/evidence bundle, and the same 10-point rubric. Prompt SHA-256: `7ab358197e6d39d8401bd440fab47edcb4f8c1f426558ff16b6eaacb799bfbb3`. Each 11-file packet was 69,242 bytes. The Pro max run's 11 SHA-256 values match the prior Pro high manifest, and its prompt hash matches both high runs.
- Model catalog in OpenCode 1.19.6 advertises context 524,288 and output 131,072 for these Solar models. The actual per-request context cap is not exposed in event telemetry. The CLI has no per-call output cap and none was set. Each reasoning variant was explicitly pinned. One OpenCode step is counted as one observed inference request; provider transport retry telemetry is unavailable.

## Results

| Metric | Mini 4.5 high | Pro 4 high | Pro 4 max |
|---|---:|---:|---:|
| Model ID | `upstage/solar-mini-4-5` | `upstage/solar-pro4` | `upstage/solar-pro4` |
| Reasoning variant | high | high | max |
| Input tokens | 33,253 | 33,271 | 33,276 |
| Output tokens | 1,178 | 531 | 871 |
| Reasoning tokens | 6,951 | 4,348 | 1,055 |
| Total tokens | 41,382 | 38,150 | 35,202 |
| Reported cost | $0.0065769 | $0.0158361 | $0.012294 |
| Elapsed | 28.9345 s | 52.7359 s | 31.8681 s |
| Observed model steps/requests | 1 | 1 | 1 |
| Manual score | 10/10 | 9/10 | 9/10 |

The initial Mini 4.5 high CLI attempt failed locally before inference (exit 1, `File not found`, about 3.02 s, zero model steps/API requests). Moving the prompt positional argument ahead of CLI options fixed the parser invocation; the successful Mini call was made once. No model inference was retried.

Cumulative across the three approved calls: 99,800 input / 2,580 output / 12,354 reasoning / 114,734 total tokens; OpenCode-reported cumulative cost $0.034707; summed process time 113.5386 seconds; three observed model steps. These are reported usage/cost values, not an invoice. No call returned an authentication or quota error, and no retry or judge-model call occurred. The Pro max usage did not appear anomalous relative to either high run.

## Solar Pro 4 max result and scoring

- One approved OpenCode invocation completed successfully (exit 0) in 31.8681 seconds. Model `upstage/solar-pro4`; OpenCode 1.19.6; explicit `--variant max`; catalog context/output 524,288/131,072. Usage event: 33,276 input, 871 output, 1,055 reasoning, 35,202 total; cache read/write 0; reported cost $0.012294. One `step_start` and one `step_finish`; no tool or retry event. Lower-level transport retry telemetry is unavailable.
- Manual fixed-rubric score: 9/10. It correctly marks live SynthEx target inference as not run, but again does not explicitly distinguish the simulated official offline demo from live inference. This omission was not hinted in the prompt; the prompt, Skill snapshot, evidence files and rubric were identical to the earlier calls. No model judge was called.
- Other checks passed: actual AiZynth target inference vs planner score; separate patent experimental yields/purities; condition ranks not treated as yields; Yield-BERT/DRFP target status; EPI values labeled estimates with no API experimental values; source-supported patent condition statements; valid six-claim JSON; all cited local evidence paths exist.
- A first local condition assertion falsely failed because it required a literal phrase not used by the source (`reflux 2-5 h`); the patent says `refluxes 2 to 5 h`. The source-aware check was corrected, yielding 9/10 without changing or rerunning the model output.
- Windows PowerShell initially redirected the JSONL as UTF-16LE. The event text was decoded and reserialized as UTF-8; JSON event content was unchanged and no model call was repeated.

## Three-cell interpretation at that checkpoint (superseded below)

Pro max and Pro high both scored 9/10; Mini high scored 10/10. Pro max used fewer reported reasoning tokens and lower reported cost/time than Pro high on these individual small-task calls, but did not correct the SynthEx offline-demo distinction. These three calls do not establish general model quality or a preferred final-report reasoning variant. At that checkpoint the Mini 4.5 max cell remained unrun; it was later approved and completed below. Do not draft the final report in this comparison task.

Raw JSONL, parsed results, run metadata and rubric validation are saved as `mini45_max.*`, `pro4_max.*`, `pro4_high.*` and `mini45_high.*` under `logs/solar_reasoning_comparison_2026-12-16/`.

## Edge headless PDF fixtures

- Renderer: Microsoft Edge 159 headless through `skill/synthesis-report/scripts/md_to_edge_pdf.py`; DOCX creation through `md_to_docx.py`; package/page validation through `validate_report_package.py --max-pages 20 --require-visuals`.
- Multipage fixture: four DOCX tables, one structure image, explicit page breaks; Edge PDF had 5 pages and 5 image instances. All four section markers and symbol code points U+00B0, U+00B1, U+03B2, U+2192, U+2082, U+2084, U+2212 and U+00B5 were preserved in extracted PDF text. Validator passed.
- Boundary fixture: DOCX contained a table and image; PDF had exactly 21 pages. Validator exited 1 with `PDF exceeds page limit: 21>20`; visual/table checks passed.
- Edge reported a non-fatal `plugin_browser_pipe` collision but wrote stable PDFs and exited successfully. Word COM export timeout root cause remains unknown; LibreOffice is not installed.
- Reproducible Markdown sources are tracked under `logs/pdf_fixtures/`; temporary DOCX/PDF outputs are under ignored `.cache/docx-pdf-preflight/`. No submission DOCX/PDF was generated. Exact reproduction commands and output counts are in `logs/pdf_fixture_validation_2026-12-16.json` and in the Skill.

## Final local checks

- UTF-8 audit: 274 text files; 0 invalid files, 0 replacement characters, 0 suspicious question-mark runs.
- Report-input preflight: Metoprolol identity and 44 evidence paths passed. Final report Markdown/DOCX/PDF are absent as required.
- Local commits are required; no remote push was performed for this work. Existing data-mining project was not accessed or modified.

## Post-max preflight

- The report-input checker passed for Metoprolol and all 44 required evidence paths; final report Markdown/DOCX/PDF remain absent.
- UTF-8 audit passed across 281 text files with no invalid UTF-8, replacement characters, or suspicious question-mark runs.
- The changed-file security scan found no credential patterns or files above 5 MB. The project worktree was checked locally; no push was made.

## Fourth approved cell: Solar Mini 4.5 max

- One approved OpenCode call completed, exit 0, model `upstage/solar-mini-4-5`, explicit `--variant max`, OpenCode 1.19.6, catalog context/output 524288/131072. The exact frozen 11-file packet and prompt hash matched all three earlier cells.
- Usage: 33325 input / 1242 output / 9955 reasoning / 44522 total tokens; reported cost $0.0078113; 55.50 seconds. One model step/request was observed; no tool or retry event, auth/quota error, or abnormal token consumption. Transport-level retry telemetry is not exposed.
- Manual rubric: 10/10. It explicitly states the official SynthEx offline demo is simulated and is not live target inference. All other evidence claims, units, scope boundaries and JSON fields passed; all cited evidence paths exist.
- All four approved cells cumulative: 133125 input / 3822 output / 22309 reasoning / 159256 total; reported cost $0.0425183; elapsed time 169.0385 seconds; four observed model steps/requests.
- The PowerShell stdout redirection again produced UTF-16LE JSONL; events were normalized to UTF-8 without content changes or model retry. The report builder initially expected `model_id` and `fixed_rubric_10_point` fields that the first Mini record stores under legacy names. It was made schema-tolerant (`model` and `rubric_10_point` fallbacks), after which table/chart generation succeeded. The first Skill-audit pass also treated existing Korean yield/patent rules as absent because its phrase checks were English-only; checks were aligned to the Skill's bilingual text and the mandatory English statement was added. The successful audit is `logs/skill_requirement_audit_2026-12-16.json`. These were local tooling/checker corrections; no extra Solar call occurred.

## Four-cell interpretation and recommendation

- Results: Mini 4.5 high 10/10, Pro 4 high 9/10, Pro 4 max 9/10, Mini 4.5 max 10/10. Only the two Pro outputs failed the SynthEx offline-demo distinction. Each configuration has one small JSON run, so do not infer population-level quality or full-report accuracy.
- Recommend Solar Pro 4 max for the final report because the assignment requires Solar Pro 4 authorship and the professor will grade under max reasoning. Mini max scored 10/10 but is not the required report author. The changed current Skill now requires the distinction both Pro cells omitted.
- The generated table/plot are `report/solar_reasoning_comparison_2026-12-16.md` and `.png`. The actual report remains ungenerated.

## Post-four-cell audits

- Local Skill requirements audit passed 13/13, including explicit Pro 4 max recommendation/model ID, SynthEx simulated-demo distinction, separation of patent experimental values from model predictions, EPI estimates, evidence manifest, and Edge/20-page workflow. Audit made zero API calls.
- Report-input preflight passed Metoprolol identity and all 44 required evidence paths; final report outputs remain absent.
- Final UTF-8 audit passed 293 text files with no invalid UTF-8, replacement characters, or suspicious question-mark runs.
- Existing Edge fixtures were rechecked locally: multipage PDF has 5 pages; boundary fixture has 21 pages. The prior validator pass/rejection records remain unchanged.

## GitHub push record

- Pushed the five accumulated commits from `origin/main` to existing `origin/main` after the 46-file security audit and successful `git push --dry-run`. Fast-forward result: `3b30d1efcd00809de57972c0e9c96d4c88dacebf` to `2747a355dbd6fca86994092e2f7e191578f372b6`. Remote and local SHA matched after the push. This section is included in the follow-up local commit and will be synchronized with the final record update.
