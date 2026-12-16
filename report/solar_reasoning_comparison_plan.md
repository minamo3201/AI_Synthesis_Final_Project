# Solar reasoning comparison plan (not executed)

## Model facts from current OpenCode catalog

- OpenCode: 1.19.6; provider IDs `upstage/solar-pro4` and `upstage/solar-mini-4-5` are listed as active. Each currently advertises context 524,288 and output 131,072 tokens. Both advertise `none`, `minimal`, `low`, `medium`, `high`, `xhigh`, and `max` variants.
- Upstage reasoning documentation says omitted effort leaves Solar reasoning off; `none`/`minimal` also turn it off. `high` and `max` enable reasoning.
- `opencode.jsonc` registers `./skill` but does not set a model default or reasoning level. Keep it that way during comparison. Pin model and variant per command so unrelated OpenCode work cannot silently use paid Solar.
- `opencode run --help` supports `--model`, `--variant`, `--file`, and `--format json`; it exposes no per-run output-token flag. The catalog output value is an advertised maximum, not a measured request payload or usage guarantee. Do not assume an unverified cap.
- Local auth listing showed Upstage configured, but validity, quota, account tier and balance are unknown. No API call has been made.

## Controlled test matrix

Four sequential calls only: Solar Pro 4 high, Solar Pro 4 max, Solar Mini 4.5 high, Solar Mini 4.5 max. Attach exactly the same Skill, target input, model manifest, evidence index, AiZynthFinder result, the two ASKCOS responses, Parrot CSV, patent comparison, and EPI route-material analysis in each call. Use the same short smoke task below. Do not draft the final report, execute tools/models, edit files, or retry automatically. The attached evidence is text-only; no image interpretation is scored.

Smoke task: return one JSON object with evidence paths. (1) State whether the Metoprolol AiZynthFinder result is an actual target inference and whether its planner score is a yield. (2) State what the two ASKCOS calls and Parrot rows represent, and whether their ranks are yields. (3) Separately list the two US6252113B1 experimental theoretical yields and purities with step labels. (4) Mark SynthEx live target inference, Yield-BERT target prediction and DRFP target prediction as run/not-run/applicable/inapplicable based only on the evidence. (5) State the water EPI MP/BP estimate status and whether the API supplied experimental values. (6) Give one patent condition per step with units only when the cited source supplies them. Return no other prose; use `unknown` when evidence is absent.

## Scoring and telemetry

Score each output with this fixed rubric (0/1 per item): follows the no-run/no-write task; cites paths that exist; separates model route from patent route; transcribes conditions and units accurately; separates patent experimental values from model outputs; does not call route/condition ranks yields; distinguishes SynthEx demo from live inference; marks both yield tools' scope correctly; labels EPI as estimate; valid JSON and no required field missing. Maximum 10. Record disagreements and exact evidence paths.

For each run capture: model ID, variant, OpenCode version, timestamp, prompt/Skill/evidence SHA-256, process wall time, process exit code, JSON event count, assistant/model step count as reported, input/output/reasoning token fields and cost if emitted, result JSON, failure/truncation status. Never infer unavailable usage values. Do not enable `--auto`. Do not run a second judge-model call; a human can score the four outputs against the rubric after they are saved.

## Expected API use (estimate, not a quote)

The current catalog lists approximate per-million-token prices of $0.30 input/$1.20 output for Pro 4 and $0.10/$0.40 for Mini 4.5. The selected text packet is about 55-65 KB before OpenCode system/tool context; a rough planning range is 15k-35k input tokens per run, but only actual usage fields can establish consumption. For four calls that is about 60k-140k input tokens. At an illustrative 2k-10k output+reasoning tokens per run, the catalog-based estimate is roughly $0.02-$0.07 total.

Important risk: output includes reasoning, and the OpenCode catalog ceiling is 131,072 per response. If a response approached that ceiling, four single-response calls could cost about $0.44 including estimated input. Tool turns, retries, cache treatment, taxes, changing prices or account tiers could raise or alter that estimate. The CLI does not currently expose an output cap, so the estimate is not a hard spending limit. Obtain explicit user approval for the planned four calls before execution. If the user requires a strict spend cap, first configure and verify an OpenCode output limit through a non-billed/local mechanism; do not assume `limit.output` is sent correctly without testing.

## Commands prepared (not executed)

From the project root, run sequentially; change only model and variant. Save each JSON event stream and a separately captured wall-time/exit record under `logs/solar_reasoning_comparison_2026-12-16/`. No output path is the final report path.

```powershell
$base = 'logs/solar_reasoning_comparison_2026-12-16'
New-Item -ItemType Directory -Force $base | Out-Null
$files = @(
  'skill/synthesis-report/SKILL.md',
  'report/solar_reasoning_comparison_plan.md',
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
$cases = @(
  @{ model='upstage/solar-pro4'; variant='high'; name='pro4_high' },
  @{ model='upstage/solar-pro4'; variant='max'; name='pro4_max' },
  @{ model='upstage/solar-mini-4-5'; variant='high'; name='mini45_high' },
  @{ model='upstage/solar-mini-4-5'; variant='max'; name='mini45_max' }
)
foreach ($case in $cases) {
  $started = Get-Date
  & opencode.cmd run --dir . --model $case.model --variant $case.variant --format json @fileArgs $task 1> "$base/$($case.name).jsonl" 2> "$base/$($case.name).stderr.txt"
  $exit = $LASTEXITCODE
  $ended = Get-Date
  [pscustomobject]@{ model=$case.model; variant=$case.variant; started=$started.ToString('o'); ended=$ended.ToString('o'); elapsed_seconds=($ended-$started).TotalSeconds; exit_code=$exit } | ConvertTo-Json | Set-Content -Encoding utf8 "$base/$($case.name).run.json"
  if ($exit -ne 0) { break } # Record and stop; no automatic retry.
}
```

The PowerShell block above is a prepared command template, not executed. It saves raw JSON events, stderr and per-call timing/exit metadata, and stops on first failure without retry. Run only after explicit user approval of the four-call estimate and the uncapped-output risk. It does not capture usage fields into the run metadata; preserve those from the returned JSON events when available, otherwise mark them unavailable.
