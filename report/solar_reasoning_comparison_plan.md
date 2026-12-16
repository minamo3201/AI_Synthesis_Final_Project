# Solar reasoning comparison (all four approved cells completed once)

## Model facts from current OpenCode catalog

- OpenCode: 1.19.6; provider IDs `upstage/solar-pro4` and `upstage/solar-mini-4-5` are listed as active. Each currently advertises context 524,288 and output 131,072 tokens. Both advertise `none`, `minimal`, `low`, `medium`, `high`, `xhigh`, and `max` variants.
- Upstage reasoning documentation says omitted effort leaves Solar reasoning off; `none`/`minimal` also turn it off. `high` and `max` enable reasoning.
- `opencode.jsonc` registers `./skill` but does not set a model default or reasoning level. Keep it that way during comparison. Pin model and variant per command so unrelated OpenCode work cannot silently use paid Solar.
- `opencode run --help` supports `--model`, `--variant`, `--file`, and `--format json`; it exposes no per-run output-token flag. The catalog output value is an advertised maximum, not a measured request payload or usage guarantee. Do not assume an unverified cap.
- Local auth listing showed Upstage configured, but validity, quota, account tier and balance remain unknown. One Solar Mini 4.5 high inference has now completed; see `logs/solar_reasoning_test_2026-12-16.md`.

## Controlled test matrix

The full matrix has four one-off cells: Solar Pro 4 high, Solar Pro 4 max, Solar Mini 4.5 high, Solar Mini 4.5 max. Execute at most one cell after separate user approval; do not batch or loop through cells. The first cell actually run was Solar Mini 4.5 high. Attach the same Skill, this comparison plan, target input, model manifest, evidence index, AiZynthFinder result, both ASKCOS responses, Parrot CSV, patent comparison, and EPI route-material analysis in every cell. Use the same short smoke task below. Do not draft the final report, execute chemistry tools/models, edit project outputs, or retry automatically. The attached evidence is text-only; no image interpretation is scored. Frozen first-call input snapshots are under `logs/solar_reasoning_comparison_2026-12-16/input_snapshot/`; the later Skill/plan edits concern PDF workflow and results tracking, not the fixed test input.

Smoke task: return one JSON object with evidence paths. (1) State whether the Metoprolol AiZynthFinder result is an actual target inference and whether its planner score is a yield. (2) State what the two ASKCOS calls and Parrot rows represent, and whether their ranks are yields. (3) Separately list the two US6252113B1 experimental theoretical yields and purities with step labels. (4) Mark SynthEx live target inference, Yield-BERT target prediction and DRFP target prediction as run/not-run/applicable/inapplicable based only on the evidence. (5) State the water EPI MP/BP estimate status and whether the API supplied experimental values. (6) Give one patent condition per step with units only when the cited source supplies them. Return no other prose; use `unknown` when evidence is absent.

## First approved test: Solar Mini 4.5 high

- Result: one model step, valid JSON and manual score 10/10 on the fixed rubric. All cited evidence paths existed. No tool event or retry was observed. Exact output is preserved in `logs/solar_reasoning_comparison_2026-12-16/mini45_high.jsonl` and parsed JSON in `mini45_high.result.json`.
- OpenCode 1.19.6 selected `upstage/solar-mini-4-5`, `--variant high`; local catalog limits were context 524,288 and output 131,072. Provider usage event: input 33,253, output 1,178, reasoning 6,951, total 41,382 tokens; cache read/write 0; reported cost $0.0065769; wall time 28.93 seconds. One model step / one inference request was observed. OpenCode does not expose lower-level transport retry telemetry in this run, so the count is the observed inference step count.
- Initial local CLI argument parse attempt exited 1 in 3.02 seconds with `File not found` and emitted no model step; zero API requests. The prompt was moved before the options in the successful one-call invocation. No other reasoning cell has run.
- The pass applies only to this short evidence-check task at Mini high. It does not determine the best reasoning level for the final report. Professor's max baseline remains the grading-aligned setting pending the remaining independently approved comparisons.

## Scoring and telemetry

Score each output with this fixed rubric (0/1 per item): follows the no-run/no-write task; cites paths that exist; separates model route from patent route; transcribes conditions and units accurately; separates patent experimental values from model outputs; does not call route/condition ranks yields; distinguishes SynthEx demo from live inference; marks both yield tools' scope correctly; labels EPI as estimate; valid JSON and no required field missing. Maximum 10. Record disagreements and exact evidence paths.

For each run capture: model ID, variant, OpenCode version, timestamp, prompt/Skill/evidence SHA-256, process wall time, process exit code, JSON event count, assistant/model step count as reported, input/output/reasoning token fields and cost if emitted, result JSON, failure/truncation status. Never infer unavailable usage values. Do not enable `--auto`. Do not run a second judge-model call; a human can score the four outputs against the rubric after they are saved.

## Expected API use (estimate, not a quote)

The OpenCode catalog lists $0.10 input/$0.40 output per million tokens for Mini 4.5 and $0.30/$1.20 for Pro 4. The first Mini high run used 33,253 input tokens, 1,178 output tokens and 6,951 reasoning tokens, and the OpenCode usage event reported $0.0065769. This is one observed call, not a guarantee for the other variants.

Important risk: output includes reasoning, and the OpenCode catalog ceiling is 131,072 per response. Mini 4.5 output at that ceiling alone would be about $0.0525 at the listed rate; input and service pricing/overhead could add more. Tool turns, retries, cache treatment, taxes, changing prices or account tiers could change charges. The CLI does not currently expose a per-run output cap, so this ceiling is not enforced by the prepared command as a spend limit. Obtain separate user approval for each remaining one-off call before execution; do not batch the cells.

## Commands prepared (not executed)

From the project root, run sequentially; change only model and variant. Save each JSON event stream and a separately captured wall-time/exit record under `logs/solar_reasoning_comparison_2026-12-16/`. No output path is the final report path.

```powershell
$base = 'logs/solar_reasoning_comparison_2026-12-16'
New-Item -ItemType Directory -Force $base | Out-Null
$files = @(
  'logs/solar_reasoning_comparison_2026-12-16/input_snapshot/SKILL.md',
  'logs/solar_reasoning_comparison_2026-12-16/input_snapshot/solar_reasoning_comparison_plan.md',
  'results/metoprolol/input.json',
  'results/metoprolol/model_versions.json',
  'results/metoprolol/normalized/evidence_index.json',
  'results/candidate_screening/metoprolol/aizynthfinder.json',
  'results/model_smoke_tests/askcos/metoprolol_step2_response_20261215_145218_14390.json',
  'results/model_smoke_tests/askcos/metoprolol_step3_response_20261215_145306_14911.json',
  'results/candidate_screening/parrot_candidate_conditions_2026-12-15.csv',
  'report/metoprolol_model_patent_comparison_2026-12-16.md',
  'results/epi_suite_route_materials/analysis.md'
)
$fileArgs = @(); foreach ($f in $files) { $fileArgs += @('--file', $f) }
$task = 'Read the attached Skill and evidence. Perform only the six-claim smoke task in report/solar_reasoning_comparison_plan.md. Do not call tools, execute models, edit files, draft the final report, or retry. Return only the requested JSON; use unknown when unsupported.'
# Select exactly one test only after that specific call is approved.
$model = 'upstage/solar-pro4'
$variant = 'high'
$name = 'pro4_high'
$started = Get-Date
& opencode.cmd run $task --dir . --model $model --variant $variant --format json @fileArgs 1> "$base/$name.jsonl" 2> "$base/$name.stderr.txt"
$exit = $LASTEXITCODE
$ended = Get-Date
[pscustomobject]@{ model=$model; variant=$variant; started=$started.ToString('o'); ended=$ended.ToString('o'); elapsed_seconds=($ended-$started).TotalSeconds; exit_code=$exit } | ConvertTo-Json | Set-Content -Encoding utf8 "$base/$name.run.json"
if ($exit -ne 0) { throw "Call failed; record it and stop. Do not retry automatically." }
```

This is a prepared one-call template. It uses frozen copies of the Skill and comparison-plan content supplied on the first test, so later additions to either working document do not alter the comparison packet. The first approved call used those original contents directly from the project paths. The snapshots are hash-recorded in the first-run metadata. Run only the one variant specifically approved by the user, preserve event usage fields, and stop after any failure without retry. The parsed result and 10-point manual rubric score are saved separately from the raw event stream.

## Second approved test: Solar Pro 4 high (2026-12-16)

- The same frozen input packet and byte-identical prompt were used as for Mini 4.5 high. The Pro call was one OpenCode invocation, model `upstage/solar-pro4`, explicit `--variant high`, catalog context/output limits 524,288/131,072. The actual per-request context cap is not exposed by OpenCode telemetry; no per-call output cap was set. One model step completed in 52.74 seconds with 33,271 input, 531 output, 4,348 reasoning, 38,150 total tokens; reported cost was $0.0158361. One step was observed, with no tool event or retry event. Provider transport retry telemetry is not exposed.
- Manual score: 9/10. The only failed rubric item is that the answer marks SynthEx live inference not run but does not distinguish the official simulated offline demo from live target inference. Its cited paths exist; other required claims were checked against the fixed rubric. No judge model was called.
- Mini 4.5 high scored 10/10: 33,253 input, 1,178 output, 6,951 reasoning, 41,382 total tokens; reported cost $0.0065769; 28.93 seconds. Both tests used the same 69,242-byte attachment packet and exact prompt SHA-256 `7ab358197e6d39d8401bd440fab47edcb4f8c1f426558ff16b6eaacb799bfbb3`. Pro high reported 5,773 fewer total tokens and 2,603 fewer reasoning tokens, but 647 fewer output tokens and a 1-point lower score. Its reported cost was about 2.41x Mini's and elapsed time about 1.82x. These are single small-task observations, not general performance estimates.
- Both high variants obeyed the JSON-only/no-tools task with one observed model step. This does not establish high as the appropriate final-report setting. The professor's `max` grading baseline is now tested for Pro 4 only; Mini 4.5 max remains unrun and requires separate user approval. Do not draft the final report before approval.
- Raw and parsed Pro output, telemetry, input hashes and manual scoring are in `logs/solar_reasoning_comparison_2026-12-16/pro4_high.*`. Combined test and PDF fixture results are in `logs/solar_reasoning_test_2026-12-16.md` and `logs/pdf_fixture_validation_2026-12-16.json`.


## Third approved test: Solar Pro 4 max (2026-12-16)

- Used the identical frozen Skill snapshot, comparison-plan snapshot, 9 evidence attachments and exact prompt from the prior cells. SHA-256 values matched the Pro high manifest for all 11 files; attachment bytes 69,242; prompt SHA-256 unchanged. No hint was added about the SynthEx demo distinction.
- Exact model `upstage/solar-pro4`; explicit `--variant max`; OpenCode 1.19.6; catalog context/output 524,288/131,072. A per-request context cap is not exposed, and no output cap was set. One invocation/one observed model step completed, no tools/retries/auth/quota errors; low-level provider retry telemetry is unavailable. Usage: 33,276 input / 871 output / 1,055 reasoning / 35,202 total; cost reported $0.012294; 31.87 s.
- Fixed rubric score 9/10. It correctly marked SynthEx live inference not run, but again omitted that the official offline demo is simulated and not a live target inference; this was not supplied as an extra hint. Other rubric items passed. No separate model judge was called. A first local literal check marked the patent condition wording false because the response used `2-5 h` while the source says `2?5 h` and `refluxes`; the source-aware manual check was corrected. The raw model response was not modified or rerun.
- Compared with Pro high, Pro max used 1,724 fewer total tokens and 3,293 fewer reasoning tokens; it scored the same 9/10, and its reported cost and time were lower. These are single-call observations. Mini 4.5 max completed as the fourth cell; no additional Solar call is covered by these approvals.
- Logs: `pro4_max.jsonl`, `pro4_max.result.json`, `pro4_max.run.json`, `pro4_max.validation.json`. PowerShell initially redirected the raw JSONL as UTF-16LE; its event content was decoded and normalized to UTF-8 without changing or repeating the model response.


## Fourth approved test: Solar Mini 4.5 max (2026-12-16)

- The 11 attachment hashes (69,242 bytes) and exact prompt SHA-256 matched all prior cells. Skill and plan were taken from the original comparison snapshots. No new hint was added.
- Model `upstage/solar-mini-4-5`; explicit `--variant max`; OpenCode 1.19.6; catalog context/output 524,288/131,072. A per-request context cap is not exposed and no output cap was set. One invocation/step finished in 55.50 s with 33,325 input, 1,242 output, 9,955 reasoning, 44,522 total tokens; cost $0.0078113. No tool/retry/auth/quota event; transport retry telemetry unavailable.
- Manual fixed score 10/10, including explicit statement that the simulated offline SynthEx demo is not live target inference. All local citations existed; no judge model was called.
- Four-cell Solar total: 133,125 input, 3,822 output, 22,309 reasoning, 159,256 total tokens; reported cost $0.0425183; 169.04 s summed elapsed; four observed model steps.
- The final table/figure are in `report/solar_reasoning_comparison_2026-12-16.md` and `.png`. Mini max scored 10/10, but recommend Pro 4 max for the actual report due to the explicit Solar Pro 4 author requirement and professor's max environment. This is an assignment-aligned choice, not a general quality claim.
