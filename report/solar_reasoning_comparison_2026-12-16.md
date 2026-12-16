# Solar reasoning comparison (2026-12-16)

![Matplotlib comparison chart](solar_reasoning_comparison_2026-12-16.png)

## Results

| Model / reasoning | Context / output catalog | Accuracy / rubric | Instruction compliance | Input | Output | Reasoning | Total | Time (s) | Cost (USD) | Observed calls |
|---|---|---|---|---|---|---|---|---|---|---|
| Mini 4.5 high | 524,288 / 131,072 | 10/10 | pass | 33,253 | 1,178 | 6,951 | 41,382 | 28.93 | $0.0065769 | 1 |
| Pro 4 high | 524,288 / 131,072 | 9/10 | pass | 33,271 | 531 | 4,348 | 38,150 | 52.74 | $0.0158361 | 1 |
| Pro 4 max | 524,288 / 131,072 | 9/10 | pass | 33,276 | 871 | 1,055 | 35,202 | 31.87 | $0.0122940 | 1 |
| Mini 4.5 max | 524,288 / 131,072 | 10/10 | pass | 33,325 | 1,242 | 9,955 | 44,522 | 55.50 | $0.0078113 | 1 |

All four cells used the same frozen 11-file packet (69,242 bytes), the same prompt SHA-256 `7ab358197e6d39d8401bd440fab47edcb4f8c1f426558ff16b6eaacb799bfbb3`, and the same ten-item manual rubric. OpenCode 1.19.6 catalog context/output limits were 524,288/131,072 tokens. The explicitly selected variants were `high` or `max`. The actual per-request context cap and provider transport retry telemetry are not exposed; no per-run output cap was set. One OpenCode model step was observed for each approved call.

Exact IDs: Mini 4.5 cells used `upstage/solar-mini-4-5`; Pro 4 cells used `upstage/solar-pro4`.

## Correctness and instruction adherence

- Accuracy was scored with a fixed ten-item evidence rubric: 10/10 for Mini 4.5 high, 9/10 for Pro 4 high, 9/10 for Pro 4 max, and 10/10 for Mini 4.5 max. Separate instruction-compliance check: all four returned valid six-claim JSON, cited evidence, used one observed model step, and had no tool or retry event.
- The two Pro 4 responses omitted the distinction that the official SynthEx offline demo is simulated and is not live target inference. Mini 4.5 max explicitly stated this distinction. The prompt and frozen Skill were unchanged and no hint was added. The current Skill now makes this distinction a mandatory check.
- Failed rubric item(s): `{"mini45_high": [], "mini45_max": [], "pro4_high": ["synthx_demo_distinguished_from_live_inference"], "pro4_max": ["synthx_demo_distinguished_from_live_inference"]}`. The Pro max condition-check false negative from an initial literal matcher was corrected against the patent wording without changing or rerunning the model response.

## Cumulative Solar API usage

Across these four small comparison calls: 133,125 input, 3,822 output, 22,309 reasoning, 159,256 total tokens; provider-reported cost $0.0425183; summed elapsed time 169.04 seconds; 4 observed model steps. Provider-reported amounts are not an invoice. A prior Mini high CLI parser attempt exited before inference and used zero model steps/API requests; it is excluded from this sum.

## Recommendation for the final report

Use **Solar Pro 4 max** with the explicit OpenCode model ID and variant shown below. This follows the project requirement that Solar Pro 4 generate the final report and matches the professor's max-reasoning grading environment. Mini 4.5 max tied for the highest small-task rubric result (10/10, tied with Mini 4.5 high) and had lower reported cost than Pro 4 max, but it is not the required final-report model. The one-point Pro miss is addressed by a stronger mandatory SynthEx distinction in the current Skill; do not change the frozen comparison Skill snapshots. These are single-run observations on a short JSON evidence check, not repeated trials or evidence of full-report quality. Do not run a judge model or iterative report QA loop.

```powershell
$task = '@synthesis-report Metoprolol을 대상으로 합성 경로, 반응 조건 및 수율에 관한 최종 보고서를 작성해 줘.'
opencode.cmd run $task --dir . --model upstage/solar-pro4 --variant max --format json
```

The final report has not been generated. Solar Mini 4.5 max output is not used as the submission report. Full telemetry and individual rubric checks are in `logs/solar_reasoning_comparison_2026-12-16/`; this analysis is supporting project evidence, not the final report.
