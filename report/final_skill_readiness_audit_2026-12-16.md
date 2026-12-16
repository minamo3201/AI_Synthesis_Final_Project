# 최종 Skill·재현성·Solar 보고서 준비도 감사

감사일: 2026-12-16. 최종 분석 물질은 사용자가 지정한 Metoprolol free base다. 문서의 `실행`은 로그와 raw 출력이 있는 경우만 뜻한다.

> **역사적 준비도 스냅샷:** 이 감사는 보고서 생성 전에 작성되었으므로 “실행 준비 안 됨/사용자 승인 대기” 결론은 현재 세션에 적용되지 않습니다. 사용자의 정확한 최소 프롬프트는 현재 활성 OpenCode Solar Pro 4 max 세션에 보고서 작성과 같은 세션의 로컬 검증을 승인합니다. 현재 실행 지침은 `AGENTS.md` 및 `skill/synthesis-report/SKILL.md`를 따르며, 추가 승인이나 새 세션을 요청하지 않습니다.

## 교수님 예시 보존 및 구성 대조

- `reference/ai_synthesis_final_project_example/` 추출본을 읽기 전용으로 다시 검토했다. README, SKILL, raw model data, summary/tables, 후처리 scripts 4개, 보고서 Markdown/DOCX/PDF/그림이 있다.
- 교수님 예시는 Propranolol 수업 실행에서 가져온 결과이며 해당 폴더에서 다시 실행하지 않았고, 원본 모델 실행 코드도 제공하지 않는다고 README에 적혀 있다. 이 결과는 현재 Metoprolol 프로젝트 결과로 사용하지 않았다.
- 교수님이 제공한 원본 ZIP은 저장소 `reference/` 아래에서 찾지 못했다. 추출본은 남아 있다. 현재 없는 ZIP을 외부 위치에서 찾거나 재다운로드하지 않았다.
- 예시 SKILL이 요구하는 6개 공식 모델 URL, 경로·조건·수율 적용 판정, 실제 미실행 표기, 후처리, 그림/보고서 구성을 canonical Skill에서 대조했다. 현재 코드·weights·환경의 실제 실행 범위는 아래에 분리한다.

## 일반 물질 입력 테스트와 실제 전체 pipeline 범위

- Aspirin: `prepare_target.py` input/manifest/2D 그림 성공. 이미 있는 AiZynthFinder assets와 격리 Python 환경을 재사용해 실제 CPU 추론도 성공했다. 명령은 [Aspirin run log](../logs/aspirin_generalization_aizynthfinder_2026-12-16.log)에 있다. 2개 route 반환; top route solved, 1단계, 2개 precursor가 stock으로 표시됨. 정책 search score는 0.9976287이며 수율/실험 확률이 아니다. 원시 route, summary/status는 `results/_workflow_smoke_aspirin/raw/`에 있다.
- Aspirin route template은 `Unrecognized`이고 raw component atom balance/메커니즘을 별도로 확인하지 않았다. 그러므로 이 route를 ASKCOS/Parrot 반응 입력으로 연결하지 않았으며 조건/수율 inference를 만들지 않았다.
- Paracetamol: 일반 SMILES가 RDKit으로 검증되고 C8H9NO2, 6개 고정 모델 manifest와 2D 그림이 만들어졌다. 여섯 모델 상태는 모두 `not_run`; 이 결과는 input-only smoke다.
- Metoprolol: 기존 AiZynthFinder·ASKCOS·Parrot 실제 결과, 특허 확인, MOPAC raw output, EPI 결과를 재사용한다. 이를 다시 모델 실행하지 않았다.
- Clean `.venv/repro-pipeline`에서는 과거 `pip check`, input 준비, Metoprolol evidence hash/derived output, MOPAC 좌표 export 및 DOCX fixture 검사 기록이 있다. 이번에는 API estimate의 7개 raw response hash/schema 검증을 새로 실행해 7/7 통과했다.
- **End-to-end 한계:** 빈 repo clone으로 6종 추론 전부와 후처리→최종 보고서까지 재현한 통합 smoke는 통과하지 않았다. AiZynthFinder/ASKCOS/Parrot 추론은 서로 다른 환경·assets를 요구하며, SynthEx는 인증 API를 요구한다. Yield-BERT 실행 코드는 HTE benchmark 전용이다. DRFP의 반응별 diagnostic 숫자는 해당 반응의 적용 가능성을 보장하지 않는다. 따라서 Skill은 실행 가능한 단계와 사용자 의존 단계가 함께 있는 절차서이며, GitHub만으로 결과를 재현할 수 없다.

## 모델별 artifact와 실행 재현 명령

Source commit과 target-specific statuses: [`results/metoprolol/model_versions.json`](../results/metoprolol/model_versions.json). Repository clone들의 URL/branch/commit과 아래 경로를 확인한다. 명령 중 `<...>` 표시는 실제 파일/모델 이름으로 바꿀 placeholder이며 그대로 shell에 입력하지 않는다.

| 모델 | 소스/버전 | 준비 자산·환경 | 확인된 실행 및 재현 명령 | 현재 Metoprolol 상태 / 재현 제약 |
|---|---|---|---|---|
| AiZynthFinder | `21ff546d5f22331b078390a2f12dc04defc3f39c`, v4.4.1 | `.venv/aizynthfinder`, `.cache/model-assets/aizynthfinder`; asset SHA-256은 `logs/aizynthfinder_assets_manifest.json` | `.venv/aizynthfinder/Scripts/python.exe skill/synthesis-report/scripts/run_aizynthfinder.py --smiles "<SMILES>" --output results/<slug>/raw/aizynth.json --assets-dir .cache/model-assets/aizynthfinder --iteration-limit 100 --time-limit 120 --timeout-grace 30 --max-transforms 6` | Metoprolol 실제 CPU route 성공. Assets 제외되므로 공식 asset source/해시로 별도 확보 필요. Aspirin 다른 물질 CPU smoke 성공. |
| SynthEx | branch `submission`, `e4ff392ef0e9bdd58799922444901d6e76e5e6fd` | `synthex-windows-python312.lock.txt`; live agent requires API credentials/provider. Existing WSL demo assets are simulation/demo only. | live Metoprolol command not validated. `scripts/run_synthex_wsl_demo.sh` is an offline demo and must not be labeled live inference. | target inference `not_run`; no free unauthenticated live mode verified. GitHub clone+demo weights are insufficient. |
| ASKCOS context recommender | `d3422bf7681d6dd62abec214ac2ddbb319d6031f` | WSL Ubuntu 24.04, Docker Engine 29.1.3, image `local/context_recommender:1.0-cpu-d3422bf`; raw local model data required | `wsl -d Ubuntu-24.04 -- bash -lc 'cd /mnt/c/Users/<user>/AI_Synthesis_Final_Project && bash skill/synthesis-report/scripts/run_askcos_cpu_smoke.sh skill/synthesis-report/inputs/askcos_metoprolol_step2_fp.json metoprolol_repeat_step2'` (use a unique output label) | Metoprolol two actual CPU inference calls already succeeded; do not rerun. Docker image/weights are local and not in Git; script checks RAM/disk and model files. |
| Parrot | `0fb2325567e21011589641544e32427c8244e2a9` | WSL2 Ubuntu; isolated Python 3.7 CPU env from `parrot-wsl-cpu.yaml`; archive/checkpoint hashes in `logs/parrot_assets_manifest.json` | `wsl -d Ubuntu-24.04 -- bash -lc 'cd /mnt/c/Users/<user>/AI_Synthesis_Final_Project && source <parrot-env>/bin/activate && python skill/synthesis-report/scripts/run_parrot_cpu.py --input <reviewed-reaction.txt> --output results/<slug>/raw/parrot.csv --timeout 1800 --workers 1 --batch-size 1'` | Metoprolol two actual CPU reactions already recorded. Chemistry-reviewed reaction SMILES required; memory and disk guards are built in. Use no project path with real personal account name in submitted logs. |
| Yield-BERT / `rxn_yields` | `d9e6b87ce1b881978490d68bfc00021e3b48127a` | `.venv/yieldbert`, checkpoint `FullCV_01_split_2768/checkpoint-1730-epoch-10`, original HTE workbook; hashes in benchmark result | `.venv/yieldbert/Scripts/python.exe skill/synthesis-report/scripts/run_yieldbert.py --output results/yieldbert_reference_dataset/heldout_metrics_repeat.json` | Adapter is official Buchwald–Hartwig held-out benchmark only; not arbitrary target-reaction inference. Metoprolol target `not_run/inapplicable`. Never overwrite existing output path. |
| DRFP | `f3b713446a3c869d56d1f40ae4884e5ade796c83`, DRFP `0.1.dev1+gf3b713446` in recorded benchmark | `.venv/drfp`; AZ split artifact; hash in `results/drfp_reference_dataset/heldout_metrics.json` | Benchmark: `.venv/drfp/Scripts/python.exe skill/synthesis-report/scripts/run_drfp_yield.py --output results/drfp_reference_dataset/heldout_metrics_repeat.json`. Optional `--reaction "<reaction-SMILES>"` yields only a diagnostic numeric output. | The target-route reactions are outside demonstrated training scope; no valid Metoprolol yield. Fingerprint package by itself is not a regressor. Never overwrite current benchmark. |

The EPI runner is separately reproducible with `run_epi_suite_batch.py`; this is a public internet service, not a model checkpoint contained in Git. MOPAC executable/data and the omitted files above are additional local dependencies. `results/` contains selected derivative evidence but intentionally excludes large assets/source clones.

## Harness state and exact user action

| Harness | 설치·발견 상태 | Auth 요구 |
|---|---|---|
| OpenCode | global `1.19.6`, `opencode.jsonc` points at `./skill`; `opencode.cmd debug skill` includes canonical Skill | `opencode auth login` provider OAuth/API configuration required for inference. `.ps1` shim was blocked by current PowerShell execution policy; use `opencode.cmd`. |
| Pi | local `@mariozechner/pi-coding-agent 0.73.1`; offline RPC `get_commands` returned `skill:synthesis-report` through `.agents/skills` forwarding entry | provider API key/OAuth is required; no provider authenticated. |
| Feynman | local `0.5.85`; `doctor` says Pi runtime OK, 0 authenticated provider/model, no default model; Pandoc missing; Feynman skill-specific inference not run | `feynman model login <provider>` then `feynman model set <provider/model>` requires the user's provider account/API credential. |

Do not paste secrets into chat or project files. If the user later authorizes use of a free/approved provider, enter credentials only in each harness's interactive local OAuth/key flow. Keep the same prompt, canonical Skill path and input; record provider/model and versions, but never key values. Inference still must be separately permitted if the provider may bill. For Feynman, set the same ignored local profile used in the diagnostic before login: `$env:FEYNMAN_TELEMETRY='off'; $env:DO_NOT_TRACK='1'; $env:FEYNMAN_HOME=(Resolve-Path .venv/harnesses/feynman-home).Path`; then `node .venv/harnesses/node_modules/@companion-ai/feynman/bin/feynman.js model login <provider>` followed by `... model set <provider/model>`. For Pi, start its local CLI and use its provider login flow; environment/API tokens must stay in the user's local secret store.

After the user has configured a non-billed/approved provider locally, these commands are prepared (not executed); replace `<provider/model>` with a model they have selected. They use the same minimal prompt and attach the same canonical Skill:

```powershell
# OpenCode: run's model call; project config discovers ./skill and the file is attached explicitly
& "$env:APPDATA\npm\opencode.cmd" run --dir . --model <provider/model> --file skill/synthesis-report/SKILL.md --file report/solar_pro4_prompt.md "Follow the attached synthesis-report Skill and generate report/metoprolol_final.md from its listed evidence files. If any path cannot be read, stop and report it; do not invent values."

# Pi: local runtime with explicit same Skill and input packet
node .venv/harnesses/node_modules/@mariozechner/pi-coding-agent/dist/cli.js --model <provider/model> --skill skill/synthesis-report/SKILL.md --print "Follow report/solar_pro4_prompt.md and generate report/metoprolol_final.md. Read only its listed project evidence; stop on inaccessible files; do not invent values."

# Feynman: --prompt is its one-shot prompt option; model provider must already be configured
node .venv/harnesses/node_modules/@companion-ai/feynman/bin/feynman.js --model <provider/model> --cwd (Get-Location).Path --prompt "Follow report/solar_pro4_prompt.md and the canonical skill/synthesis-report/SKILL.md. Generate report/metoprolol_final.md from its listed project evidence; stop on inaccessible files; do not invent values."
```

These harness commands are not equivalent to Solar Pro 4 and cannot replace the mandated final author. Use them only for an explicitly requested harness comparison after auth; final prose still must come from Solar Pro 4.

## Discovery Studio user procedure

1. Visit [official Discovery Studio Visualizer download](https://discover.3ds.com/discovery-studio-visualizer-download) on the user's computer.
2. The official page requires a registration form. The user completes that form directly if desired; no credentials or personal details should be sent to the agent or saved in Git.
3. Download the Windows Visualizer installer from the official page and verify the publisher/source. If setup asks for administrator elevation, stop before accepting and request separate authorization.
4. Open the installed program; choose **File → Open** and select `results/metoprolol/figures/metoprolol_mopac_pm7_geometry.sdf`.
5. Verify the parsed atom/bond count (44 atoms), hydrogens, connectivity and neutral free-base identity. Display a 3D ball-and-stick representation and export a screenshot. Record Visualizer version, SDF SHA-256, view settings, exact operations and output path.
6. Treat this as visualization only. Do not claim substrate accessibility, docking, interaction energy or crystal structure unless the product exposes a validated named calculation and it is actually executed.

## Solar Pro 4 보고서 최종 준비 판정

Historical conclusion at the time of this audit: evidence and fixtures were prepared while no Solar report-author session was active. The current OpenCode session is the report-author and can read the registered project Skill/evidence; the exact short prompt authorizes generation and local verification without further user interaction. The remaining check is the actual Solar-authored report and finalizer result.

The minimum prompt is in [`solar_pro4_prompt.md`](solar_pro4_prompt.md). The active Solar session must generate Markdown, then run content/numeric checks and convert/validate in that same session. Solar may correct its own draft from evidence for at most two rounds. Never let Codex or a person manually edit final report prose.

Solar Pro 4 has no callable CLI/API integration in the Codex workspace; the report-author is the active OpenCode session. The exact short prompt is sufficient authorization. Do not ask the user to reopen, rerun, reapprove, or switch sessions. If a real file/tool blocker remains after same-session local remediation, state its exact path/error without substituting another model.
