# Harness reproducibility and final-report execution plan

Audit date: 2026-12-16. No Solar API request was made for this audit, and no final report was generated.

> **Historical execution plan.** Its approval and pending-report notes describe the earlier audit checkpoint and are superseded for the current report by `AGENTS.md` and `skill/synthesis-report/SKILL.md`: the exact minimum prompt authorizes the active OpenCode Solar Pro 4 max session to generate and locally validate the report in that session. Do not request another approval or launch a second Solar session. Pi credential setup remains separately gated.

## Status matrix

| Harness | Installed/version | Solar Pro 4 route | Authentication | Same Skill status | Conclusion |
|---|---|---|---|---|---|
| OpenCode | 1.19.6 | Existing active `upstage/solar-pro4`, `--variant max` | Provider is configured; never inspect/print secret | Project config points to `./skill`; current short prompt authorizes this active session | Report-author path. Generate and validate in the current session without another approval. |
| Pi | 0.73.1 | Official Pi supports custom OpenAI-compatible providers. Template is `skill/synthesis-report/harnesses/pi-upstage.models.template.json`; model maps Pi `xhigh` to Upstage `max` | Pi has a separate empty local auth store; no key/model configured. Do not extract OpenCode credentials. | Existing `.agents/skills/synthesis-report/SKILL.md` forwards to canonical Skill, and Pi RPC previously listed the skill. A credential-free local `--list-models` check accepted the template and displayed the model; inference is untested. | Possible after user supplies/configures a separate approved Upstage credential; not equivalent-tested. |
| Feynman | 0.5.85 | Custom OpenAI-compatible providers are supported generally, but Feynman explicitly rejects Pro-class model IDs, including Solar Pro 4 | Feynman doctor reports zero authenticated providers/models and no default model | Pi-based skill loader is present; local doctor runs. Pro 4 invocation is blocked by Feynman's own policy. | Cannot run the required Pro 4 test in Feynman. Do not evade the restriction by renaming/aliasing the model. |

OpenCode's saved auth is isolated in its own auth store. Pi and Feynman use separate stores. There is no verified native shared-auth mechanism. Never copy the OpenCode auth file or print the key. If a Pi test is later approved, configure a user-owned `UPSTAGE_API_KEY` environment variable or enter a separately approved key through the official setup flow. The checked-in Pi template contains only an environment-variable reference, never a secret.

## Official integration and model settings

- Upstage documents OpenAI-compatible chat at `https://api.upstage.ai/v1`, Solar Pro 4 as `solar-pro-4`, and reasoning levels `low`, `medium`, `high`, `xhigh`, and `max`. Omitted reasoning is off. Higher effort can increase output-token use, latency, and cost; it does not guarantee better results. See [Upstage reasoning](https://console.upstage.ai/docs/capabilities/generate/reasoning) and [API quickstart](https://console.upstage.ai/docs/capabilities/generate/chat).
- OpenCode project configuration discovers the project Skill folder and its CLI accepts explicit `--model` and `--variant`; see [OpenCode Skills](https://opencode.ai/docs/skills/) and [providers](https://opencode.ai/docs/providers).
- Pi's installed version supports custom providers and reasoning-level mapping. The template maps its maximum available level `xhigh` to the provider value `max`; this mapping has not been API-tested and must be confirmed from request telemetry in an approved non-final smoke call.
- Feynman's official setup guide permits custom OpenAI-compatible providers but states Pro-class model IDs are rejected. Its local package also contains this explicit restriction. See [Feynman setup](https://feynman.is/docs/getting-started/setup/).

## Safe, minimal test plan for Pi (requires separate authorization/key)

1. Copy the template to the user's Pi config directory (`$env:USERPROFILE\.pi\agent\models.json`) only after obtaining approval for a Solar API call. Do not put the key in the file; preserve `$UPSTAGE_API_KEY` as the environment resolver.
2. In the current shell, obtain the key from the user's approved secret manager without echoing it, then set `$env:UPSTAGE_API_KEY`. Do not save it in project files, logs, command history, or Git.
3. Verify the custom model appears in Pi's local model list without sending a prompt. Record model ID/config hash, not credential data.
4. Use the same canonical Skill and frozen small JSON task as the prior comparison, with read-only tools and one model request. Run with Pi `--model upstage/solar-pro-4:xhigh` (or `--thinking xhigh`), and verify provider request telemetry says `reasoning_effort=max`. A local model-list check already parsed the template offline; it made no provider request. If telemetry does not prove the mapping, stop and mark it unverified; do not run the final report in Pi.
5. Save one response, request counts, input/output/reasoning tokens, elapsed time, cost, and the same rubric score. No automatic retry or judge call.

Feynman can only receive a non-Pro model request under its current policy. Such a run cannot test parity with the required Solar Pro 4 max setup. Skill discovery can be checked without a model call, but Pro 4 execution must remain marked blocked.

## Skill and evidence behavior

The canonical detailed instructions remain `skill/synthesis-report/SKILL.md`. OpenCode is configured for `./skill`; Pi's `.agents/skills/synthesis-report/SKILL.md` bridge points to the canonical Skill. Feynman uses the Pi-derived skill loader, but an end-to-end Feynman Skill execution was not verified. A short prompt is sufficient only when the harness actually loads the Skill and grants read access to the project evidence files. Keep the final generation command rooted at the repository so relative evidence paths resolve.

The Discovery Studio images (`results/metoprolol/figures/metoprolol_DS_ball_stick_report.png`, `..._CPK_report.png`) are visual depictions of the existing gas-phase PM7 geometry. They do not quantify reactive-site accessibility. RDKit/FreeSASA values in `results/metoprolol/reactive_site_accessibility/analysis.json` are a separate, static, single-conformer surface-exposure proxy. They are not a Discovery Studio calculation, reaction trajectory, transition-state/accessibility score, rate/selectivity, or yield. The Skill and evidence manifest must retain this distinction.

## Clean-checkout reproducibility audit

A fresh local clone at `.cache/harness-clean-clone-2026-12-16` passed the report-input preflight (59 files checked, 0 missing/errors) and Skill audit (13/13). The expected final Markdown, DOCX, and PDF are correctly absent. This proves tracked evidence/Skill preflight only, not full model inference.

The first attempt to recompute RDKit/FreeSASA outputs in the clone stopped because the checkout changed raw MOPAC `.out` line endings under the machine-wide `core.autocrlf=true`; its SHA-256 guard correctly failed. An initial comparison command also looked in the wrong nested output directory and did not compare anything. Added and committed `.gitattributes` marking `results/mopac_metoprolol/*.out` as `-text`, then created a second clean clone at `7f5296c`. In the fresh clone, the 61-file input check passed with zero missing/errors, the Skill audit passed 13/13, the four-geometry RDKit/FreeSASA run completed, and SHA-256 for both `analysis.json` and `site_sasa.csv` exactly matched the tracked originals. This verifies those tracked inputs and this derived workflow only; it does not establish full six-model inference reproducibility. No original output was overwritten.

## Final report run (not authorized yet)

Historical command template; the current user prompt already authorizes the active report session. Do not launch this command as a separate/second Solar session:

```powershell
$task = '@synthesis-report Metoprolol을 대상으로 합성 경로, 반응 조건 및 수율에 관한 최종 보고서를 작성해 줘.'
opencode.cmd run $task --dir . --model upstage/solar-pro4 --variant max --format json
```

This is one deliberate report-generation pass, not an iterative Edit/QA cycle. Save the Markdown at `report/metoprolol_final.md`; then derive DOCX/PDF from that same Markdown and validate the actual rendered PDF page count (`<=20`) using the existing documented Edge pipeline. Do not hand-edit report prose.

Historical usage note: the four prior approved smoke calls used 159,256 total tokens and provider-reported cost `$0.0425183`; the final-report cost was not measured. The current user has authorized the active Solar session through the exact report prompt. This historical estimate is not an approval gate for that session and does not authorize any additional Solar/API call.

Catalog metadata previously observed in OpenCode was 524,288 context / 131,072 output; the effective per-request context cap and transport retry telemetry are not exposed. The active report session uses the existing authorization once; record any available usage/cost. Do not start a new Solar request. If local validation fails, inspect evidence and correct the Solar-authored draft in this same session for at most two rounds; never alter evidence or suppress errors.

## Remaining gaps

- Historical checkpoint: final outputs were pending at the time this plan was first written; current artifact state is recorded in `PROGRESS.md`.
- Pi's Solar provider mapping is prepared but unauthenticated and untested; a separate authorized key and API-call approval are required.
- Feynman cannot run Solar Pro 4 because of its Pro-class restriction.
- Full model-stack clean-room inference is not proven by the passing manifest/Skill checks; model weights, service assets, and credentials have separate acquisition requirements.
- A PowerShell terminal read initially rendered Korean text as mojibake. A direct UTF-8 code-point scan of `SKILL.md`, `PROGRESS.md`, `PROJECT_PLAN.md`, and the three audit Markdown files found zero U+FFFD replacement characters; the files themselves are UTF-8 text and were not rewritten. The earlier terminal appearance was an output-encoding/display issue, not confirmed file corruption.
