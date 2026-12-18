# HACL AI 검증로그 근거 정리

- 정리 기준일: 2026-12-16 (Asia/Seoul)
- 용도: 교수님 양식의 7개 항목에 옮길 검증 가능한 사실과 근거 경로를 모은 작업 문서입니다. 최종 제출용 서술문은 `logs/HACL_AI_verification_draft.md`입니다.
- 양식 확인: 프로젝트 루트와 추출된 `reference/ai_synthesis_final_project_example/`에서 `AI 검증로그 양식_코딩에이전트용.hwpx` 및 `.hwpx` 파일을 찾지 못했습니다. 이 문서는 사용자가 제공한 7개 항목 설명에 맞춰 작성했으며, 실제 HWPX에 옮길 때 필드명/체크박스는 원 양식과 대조해야 합니다.
- 보호: API 키, 비밀번호, 사용자 인증정보는 기록하지 않았습니다. 보고서 생성 실패 OpenCode 기록은 로컬 비공개 세션에서 안전하게 필요한 메타데이터만 확인했습니다.

## ① 사용 AI 도구

| 도구 | 확인 버전/모델 | 실제 사용 구분 | 확인 근거 및 한계 |
|---|---|---|---|
| Codex CLI | `codex-cli 0.177.4` 설치 확인 | CLI 버전 명령만 확인했습니다. 프로젝트의 개별 명령을 Codex CLI로 직접 호출했다는 로그는 확인되지 않았습니다. 이 작업 공간의 코딩 에이전트는 Codex로 사용되었으나, 실제 백엔드 배포 모델 ID/빌드 표시는 제공되지 않아 미확인으로 남겼습니다. | `codex.cmd --version`; 현재 시스템/대화의 모델 메타데이터는 정확한 API 모델 ID를 노출하지 않았습니다. Git author `Codex (AI Synthesis Project)`는 커밋 작성자 식별값이지 모델 버전 증거가 아닙니다. |
| OpenCode | 1.19.6 | Solar 비교 검증용 실제 모델 호출 4회: Mini 4.5 high/max, Pro 4 high/max 각 1회. 이후 Pro 4 max 최종 보고서 생성 시도 관련 세션 2개가 확인되었습니다. | `report/solar_reasoning_comparison_2026-12-16.md`, `logs/solar_reasoning_comparison_2026-12-16/`, `logs/solar_final_report_failure_2026-12-16.md`. 인증 키는 확인/복사/기록하지 않았습니다. |
| Solar Pro 4 | OpenCode model `upstage/solar-pro4`; reasoning `max` | 소규모 JSON 비교 1회와 사용자가 수행한 최종 보고서 생성 1회에서 실제 호출하였습니다. 세 산출물은 생성되고 형식 검증을 통과했으나 본 감사에서 제출 전 중대 내용 오류를 발견하였습니다. | `logs/final_report_quality_audit_2026-12-16.md`; OpenCode sanitized session export 및 사용자가 확인한 결과. 세부 snapshot은 provider 메타데이터 범위입니다. |
| Solar Mini 4.5 | `upstage/solar-mini-4-5` | high 1회, max 1회 소규모 JSON 비교 검증에 사용하였습니다. 최종 보고서 저자로 사용하지 않았습니다. | 위 reasoning comparison 보고서 및 실행별 `.run.json`. |
| Pi | `@mariozechner/pi-coding-agent 0.73.1` | Skill 등록 확인 및 사용자 인증 없이 오프라인 custom-model list 확인만 하였습니다. Solar 추론 호출은 없었습니다. | `.agents/skills/synthesis-report/SKILL.md`, `skill/synthesis-report/harnesses/pi-upstage.models.template.json`; `.cache/pi-upstage-template-validation/`의 일회성 로컬 확인은 Git 제외입니다. |
| Feynman | `0.5.85` | 설치/doctor 확인만 하였습니다. provider 0개, 인증 모델 0개였으며 Solar Pro 4는 Pro-class ID 차단으로 실제 호출하지 않았습니다. | `report/harness_reproducibility_and_final_report_plan_2026-12-16.md`; 공식 설정 문서는 Pro-class 모델 ID 거부를 명시합니다. |
| ChatGPT 보조 활용 | 정확한 별도 model ID/version 미확인 | 프로젝트 요구사항 정리 및 대화형 지원의 별도 사용 기록은 확인되지 않았습니다. 현재 코딩 지원은 Codex agent 세션으로 수행되었습니다. | 모델 식별 메타데이터 미노출. HWPX에는 확인 가능한 도구명만 쓰고 버전을 추측하지 않습니다. |

### OpenCode 최종 보고서 관련 두 세션 메타데이터

아래 두 세션은 2026-12-16의 선행 실패 세션이며, 후속 성공 세션과 구분합니다. 선행 세션의 실패를 최종 보고서 생성 결과로 오인하지 않습니다.

| OpenCode session | 모델 메타데이터 | 입력/출력/추론 토큰 | provider 보고 비용 | 확인된 결과 |
|---|---|---:|---:|---|
| `ses_d8274b221ffeohhs6RiPMdCMCr` | OpenCode 1.19.6, `upstage/solar-pro4`, `max` | 134,578 / 1,668 / 678 | $0.064155 | manifest preflight Bash exit 0 다음, `check_numbers.py` Bash 호출에서 `--report`, `--dir`가 모두 빠져 도구 exit 1 및 argparse 오류 |
| `ses_d8276d5e2ffeKW40Fec7bpnYcm` | OpenCode 1.19.6, `upstage/solar-pro4`; variant 메타데이터 없음 | 214,067 / 2,517 / 0 | $0.1444533 | report 관련 후속 세션. 변경 파일 0개, final report 없음. 이 세션의 실행 인수에서 같은 checker 오류는 확인되지 않음 |

두 세션 합계는 입력 348,645, 출력 4,185, reasoning 678, provider 보고 비용 `$0.2086083`입니다. 이는 두 세션을 단순 합산한 것이며 단일 최종보고서 호출의 사용량이나 청구서가 아닙니다. OpenCode 정보에는 cache read 토큰도 기록되어 있습니다. 개인 정보와 임의의 명령 본문은 저장본에 남기지 않았습니다.

### 최종 보고서 성공 세션

사용자는 OpenCode에서 `skill/ 폴더의 지침에 따라 최종 보고서를 작성해 줘.`라는 최소 프롬프트로 Solar Pro 4 max를 호출하였다고 확인하였습니다. OpenCode 1.19.6, 모델 `upstage/solar-pro4`, reasoning `max`; session `ses_d8249db71ffeLccnC5jP3sncez`; 입력 206,842, 출력 14,927, reasoning 6,799 tokens, cache-read 3,998,400 tokens, OpenCode/provider 표시 비용 `$0.3280278`, 실행 315.948초(약 5분 16초)였습니다. 실제 호출 수의 별도 provider telemetry는 확인할 수 없습니다. 산출물 세 개는 디스크에서 확인했고 사용자가 성공을 보고하였습니다. 검증은 형식 통과를 뜻하며 내용상 제출 승인을 뜻하지 않습니다. 세부 해시 및 오류는 `logs/final_report_quality_audit_2026-12-16.md`에 기록하였습니다.

## ② 입력 프롬프트 요약

- 실제 사용자 입력의 범위: 프로젝트 관리 지침과 채점 기준, 공식 모델 6개 설치/실행 요청, 모델 결과 검증, Metoprolol 선정 확인, WSL2/Docker/Discovery Studio 관련 사용자 직접 수행, Solar reasoning 비교 승인, 추가 분석, 최종 보고서 실패 해결, HACL AI 검증로그 작성과 최종 push 요청을 포함하였습니다. 대화 원문은 Git에 복사하지 않았습니다.
- Solar 비교 실험에 실제 사용한 프롬프트: `logs/solar_reasoning_comparison_2026-12-16/`의 동일한 JSON 검증 프롬프트와 11개 입력 파일 스냅샷을 기준으로 하였습니다. 이는 최종 보고서 프롬프트가 아닙니다.
- 최종 보고서 생성을 위해 사용자가 앞으로 사용할 최소 프롬프트: **“skill/ 폴더의 지침에 따라 최종 보고서를 작성해 줘.”**입니다. 이것은 향후 사용 예정 문구이며, OpenCode sanitized export가 사용자 메시지 본문을 가려 실제 실패 세션에서 글자 단위로 동일하게 입력되었는지는 미확인입니다.
- 후속 성공 실행에서는 사용자가 위 최소 프롬프트를 실제로 입력하였다고 확인하였습니다. 따라서 프롬프트의 성공 사용은 확인되었으며, 과거 실패 세션 입력과의 동일성은 계속 미확인입니다.
- 실제 실패 세션 제목은 보고서/SKill 기반 요청을 나타냈고 `synthesis-report` Skill을 호출한 사실이 확인되었습니다. sanitized export 정책상 세부 사용자 프롬프트 텍스트는 노출하지 않았습니다.
- 설치/분석 프롬프트의 세부 내용은 이 문서에서 요약하였으며, 확인 가능한 모델실험 프롬프트와 reasoning 비교 프롬프트는 위 실행별 기록을 참조합니다.

## ③ AI 출력 결과 요약

| 항목 | 확인된 출력/결과 | 근거 |
|---|---|---|
| 모델 clone/환경 코드 | 6개 공식 저장소의 커밋과 역할을 `model_versions.json`에 기록하였습니다. 독립 환경 lock, CPU runner, 입력/출력 검증, 보고서 변환 코드 및 manifests를 작성하였습니다. | `results/metoprolol/model_versions.json`, `skill/synthesis-report/environments/`, `skill/synthesis-report/scripts/` |
| AiZynthFinder | Metoprolol 실제 CPU 경로 검색이 성공하였습니다. 3단계 경로 출력은 제안/경로 순위이지 실험 증거나 수율이 아닙니다. | `results/candidate_screening/metoprolol/aizynthfinder.json`, status JSON, `logs/aizynthfinder_setup_2026-12-15.md` |
| ASKCOS | WSL2 Docker CPU 서비스와 Metoprolol 두 반응 단계 조건 요청이 실제 실행되어 후보 조건 순위가 기록되었습니다. 점수/순위는 수율이 아닙니다. | `results/model_smoke_tests/askcos/`, `logs/askcos_docker_*.log`, `logs/wsl_model_execution_2026-12-15.md` |
| Parrot | WSL2 CPU 추론으로 Metoprolol 단계별 조건 순위표가 생성되었습니다. 온도 추론은 설정상 꺼져 있었고 순위 점수는 수율이 아닙니다. | `results/candidate_screening/parrot_candidate_conditions_2026-12-15*`, `logs/wsl_model_execution_2026-12-15.md` |
| SynthEx | 실시간 Metoprolol 추론은 하지 않았습니다. 공식 offline demo와 5개 checkpoint 검증은 성공했으나, 이는 시뮬레이션이며 live route inference가 아닙니다. | `results/model_smoke_tests/synthex_wsl_demo_2026-12-15/`, `logs/synthex_demo_2026-12-15.md` |
| Yield-BERT | 공식 Buchwald–Hartwig HTE held-out benchmark만 CPU에서 실행하였습니다(MAE 4.2095 percentage points, R² 0.9482). Metoprolol 특허 단계의 수율 예측은 적용 범위 밖이라 미실행/부적용입니다. | `results/yieldbert_reference_dataset/heldout_metrics.json`, `report/yield_model_applicability_2026-12-15.md` |
| DRFP | 공식 AZ held-out split과 별도 RandomForest regressor benchmark를 실행하였습니다(MAE 20.8047 percentage points, R² 0.2315). DRFP 자체는 수율 예측기가 아니며 이 benchmark를 Metoprolol 수율로 사용하지 않았습니다. | `results/drfp_reference_dataset/heldout_metrics.json` 및 같은 폴더의 benchmark 표/그림 |
| 특허 수율 | US6252113B1의 단계별 보고 수율/순도는 특허 실험값으로 분리하였습니다. 중간체 약 80% 이론 수율 및 GC purity 98%; Metoprolol base 약 95% 이론 수율 및 purity 96%로 기록되어 있으며 모델 예측값이 아닙니다. | `report/metoprolol_model_patent_comparison_2026-12-16.md`, 특허 링크 및 `results/metoprolol/` 근거 |
| MOPAC | WSL2 CPU에서 다섯 분자 PM7 gas-phase geometry optimization을 순차 수행하였습니다. 이 결과는 분리 분자의 계산 descriptor/geometry이지 반응장벽·용매 조건·실험 수율이 아닙니다. | `results/mopac_metoprolol/summary.json`, `report/mopac_metoprolol_2026-12-15.md` |
| EPI Suite | Metoprolol 및 route 관련 7종의 BP/MP 응답은 `ESTIMATED`였습니다. 응답에 실험 측정값이 없음을 확인했고, 별도 출처의 실측/공급자 자료는 구분하였습니다. | `results/epi_suite_route_materials/analysis.md`, raw JSON, `report/additional_analyses_and_harness_review_2026-12-16.md` |
| Discovery Studio | 사용자가 BIOVIA Discovery Studio Visualizer 2025 Client 25.1.0에서 MOPAC SDF를 열어 Ball-and-stick/CPK 이미지를 저장하였습니다. 3D 시각화만 실제 수행하였습니다. | `results/metoprolol/figures/metoprolol_DS_*`, `results/metoprolol/discovery_studio_visualizer_analysis.md`, `logs/discovery_studio_2026-12-16.md` |
| RDKit/FreeSASA | 기존 PM7 좌표의 단일 conformer 정적 표면 노출 proxy를 계산하였습니다. Discovery Studio 결과 또는 반응 접근성/속도 예측이 아닙니다. | `results/metoprolol/reactive_site_accessibility/analysis.json`, `site_sasa.csv`, `skill/synthesis-report/scripts/analyze_reactive_site_accessibility.py` |
| Solar reasoning | Mini high 10/10; Pro high 9/10; Pro max 9/10; Mini max 10/10. 네 셀 모두 각 1회, 같은 11-file 소규모 JSON task였습니다. Pro high/max가 SynthEx offline demo와 live inference 구분을 누락하여 Skill에 필수 문구를 보강하였습니다. | `report/solar_reasoning_comparison_2026-12-16.md`, `logs/solar_reasoning_comparison_2026-12-16/` |
| 최종 보고서 생성 | 최초 checker 오류 이후 Solar Pro 4 max가 Markdown/DOCX/PDF를 생성하였습니다. 그 사본은 `report/archive/preaudit_2026-12-16/`에 보존되었고 현재 세 경로의 SHA가 archive와 일치합니다. 최신 audit에서 지침 충돌이 보고되어 내용 검사·수정본 생성은 현재 세션에서 완료해야 합니다. | `logs/final_report_quality_audit_2026-12-16.md`, `report/archive/preaudit_2026-12-16/archive_manifest.json`, `logs/report_input_audit_2026-12-16.json` |

## ④ 검증 과정 및 오류·환각 검증 사례

| 문제 발생 | 검증 방법 | 발견 내용 | 수정/대응 | 수정 후 확인 |
|---|---|---|---|---|
| PowerShell에서 `opencode.ps1` 실행 제한 | 실행 오류 및 대체 shim 확인 | 정책 변경 없이 `.ps1`이 차단됨 | `opencode.cmd` 사용 | OpenCode 1.19.6 호출/모델 비교 실행 로그 존재 |
| Windows와 모델별 의존성 | 환경 lock, `pip check`, OS별 실행 로그 대조 | 일부 모델은 구형 Python/리눅스 의존성 필요 | 독립 venv와 Ubuntu 24.04 WSL2 환경 사용 | AiZynthFinder Windows CPU, Parrot/ASKCOS WSL2 CPU 실행 기록 |
| ASKCOS Docker build | build 로그/서비스 상태 확인 | BuildKit `buildx` plugin 누락, upstream dependency 경고 | project-owned runner에서 legacy builder fallback; upstream clone은 보존 | Docker 서비스 및 실제 API 요청 응답 성공 |
| SynthEx Windows checkpoint digest | 파일 해시 및 Linux 공식 demo validator | Windows demo의 `strategies.json` digest mismatch; 원인 단일 특정은 미확인 | WSL2 Linux에서 같은 commit과 기존 다운로드 checkpoint로 검증 | 5개 파일 offline demo validation 성공. 원인은 확정하지 않았고 live inference도 하지 않음 |
| Yield-BERT/DRFP 범위 | model cards/checkpoint/data/반응 클래스 대조 | Metoprolol 특허 단계가 확인된 학습범위와 달라 실제 수율 예측을 유효한 값으로 제시할 수 없음 | 별도 held-out benchmark만 실행하고 타깃 수율은 not_run/inapplicable 표기 | 기록/Skill 검사에서 benchmark와 타깃 예측을 분리 |
| Solar 답변의 SynthEx 설명 누락 | 고정 rubric으로 4개 reasoning 답변 수동 채점 | Pro high와 Pro max가 offline demo가 시뮬레이션이고 live target inference가 아님을 명시하지 않음. 입증된 허위 진술이라기보다 중요 상태 누락 | Skill에 두 사실을 동시에 요구하는 문구 추가 | audit_skill_requirements.py 13/13; 비교 snapshot은 변경/재실행하지 않음 |
| Word PDF export 시간 초과 | 테스트 DOCX Word COM 내보내기 상태 확인 | `ExportAsFixedFormat`/`SaveAs2`가 30초 내 완료되지 않았음; 근본 원인은 미확인 | Edge headless renderer와 실제 PDF `pypdf` 페이지 검사 준비 | 1/5-page fixture 통과, 21-page fixture 제한 초과 거부. 최종 PDF 검사는 미실행 |
| DS 접근성 기능 | 설치된 메뉴 설명 및 실제 저장 이미지 구분 | DS `Structure > Solvent Accessibility`는 protein residue 목적; 소분자 반응 접근성 계산을 완료하지 않음 | DS는 시각화로, FreeSASA는 별도 정적 proxy로 분리 | Skill/분석 문서에 두 도구의 경계 기록 |
| Discovery Studio 캡처 파일명/crop | 실제 파일명·PNG signature·해상도 확인, crop 스크립트 실행 | 원본 확장자가 `.png.png`로 저장됨. 이어 Pillow `ImageChops.grayscale` API 사용 오류와 CPK 캡처 가장자리 흰 줄로 crop 탐지가 실패함 | 원본 파일명은 보존하고 `.png` 정식 사본과 별도 보고용 crop을 생성; `ImageOps.grayscale` 사용 및 흰 경계 제외 | 두 원본은 그대로 보존; 정식 사본과 crop의 PNG 형식 및 해상도 확인 |
| Clean clone MOPAC 해시 | 원본/clone SHA-256 비교 및 Git EOL 상태 | 전역 `core.autocrlf=true`가 `.out`을 LF에서 CRLF로 바꿔 해시 실패 | `.gitattributes`에 MOPAC `.out -text` 지정 | 새 clone에서 입력검사 61 경로, Skill 13/13, SASA JSON/CSV 해시 동일 |
| Solar 최종 보고서 최초 생성 실패 | sanitised OpenCode 세션과 tool metadata, report 경로, manifest 검사 | `check_numbers.py`에 필수 `--report`, `--dir`를 전달하지 않아 해당 OpenCode Bash exit 1; 그 최초 시도에서는 Markdown 저장이 확인되지 않았고 변환 흐름이 중단됨 | 파일 존재/내용 게이트가 있는 `finalize_report.py` 및 필수 옵션 전달을 추가 | 이후 Solar 생성으로 세 파일이 생기고 12쪽 형식 검증을 통과했으나 내용 audit 실패. 기존 세 파일을 archive에 보존; 재생성본은 현재 세션에서 감사해야 함 |
| Fixture runner 콘솔 인코딩 | 첫 fixture 전체 출력/traceback | 자식 도구 로그를 Windows CP949 stdout에 출력하며 UnicodeEncodeError 발생 | 자식 Python UTF-8 출력 지정, 콘솔 로그 ASCII-safe escape | 전체 fixture 재실행 성공, 1쪽 synthetic PDF 생성 |

오류 유형 구분: checker 인수 누락과 crop API 오사용은 코드/도구 호출 오류였습니다. Windows SynthEx 해시는 플랫폼/바이트 처리 문제였으나 원인은 확정되지 않았습니다. Yield-BERT/DRFP 적용 불가와 DS protein residue 기능은 모델/기능 범위 한계입니다. Pro 4의 SynthEx 설명은 검증표에서 확인한 중요한 누락이며 이를 환각이라고 과장하지 않았습니다. 모델 점수와 수율, 특허 실험값과 예측값을 분리하였습니다.

## ⑤ Skill 수정 내용과 사용자 기여

### Skill/프로젝트 이력

- 최초에는 교수님 예시에서 디렉터리와 지원 코드를 참고해 project Skill/결과 구조를 세우되, 예시 Propranolol 실행 결과는 Metoprolol 결과로 재사용하지 않았습니다.
- 이후 공식 6개 모델의 저장소 커밋, 환경/가중치, 실제 실행/미실행, 원본 출력 경로, 재현 명령을 기록했습니다. 사용자 확인 뒤 Metoprolol을 대상 물질로 사용했습니다.
- 수율 규칙을 강화해 route/condition rank score를 yield로 부르지 않고, 특허 실험값·공개 데이터 benchmark·부적용 타깃 결과를 구분했습니다.
- EPI estimated/실측 물성, MOPAC gas-phase descriptor, Discovery Studio 시각화와 RDKit/FreeSASA proxy의 차이를 명시했습니다.
- reasoning 비교로 Solar Pro 4 max를 교수님 예정 채점 설정과 필수 저자 모델에 맞춰 권장하되, n=1의 작은 task 결과가 max의 일반적 우월성을 증명하지 않는다고 적었습니다.
- `opencode.jsonc`의 Skill source `./skill`, evidence manifest, 기본 Metoprolol target 처리, 짧은 프롬프트, 최종 보고 경로 및 검증 흐름을 정리했습니다.
- 최신 수정에서는 checker 누락 인수 재발 방지, Markdown 미생성 조기 중단, DOCX/PDF/20쪽 통합 실행, fixture, HACL evidence update 의무를 추가했습니다.

대표 Git 이력: `0985cda` 프로젝트 관리 시작; `6c11497` Metoprolol evidence/파이프라인; `99cf408` ASKCOS; `3215f1b` MOPAC; `387f0d3` reasoning 준비; `e88d2f7`, `c2ef08c`, `c907996`, `2747a35` 네 셀 비교; `79ca548` Discovery Studio; `7f5296c`, `c16d85a` 하네스/clean clone. 최종 보고서와 사후 감사 기록은 `25da7fc98f173d4c25e43634b8b616ef484d11d4`로 커밋되어 당시 origin/main과 SHA가 일치하였습니다.

### 사용자와 코딩 에이전트의 역할

- 사용자는 요구사항/채점표를 제공하고 승인한 범위, Metoprolol 최종 대상, WSL2 Ubuntu 24.04 계정·sudo 인증·Docker 설치, Discovery Studio 등록/설치/이미지 저장, Solar 비교 실험 승인, OpenCode 최종 보고서 시도, GitHub push 승인과 마감 정보를 제공하였습니다.
- Codex 에이전트는 실행 코드/Skill/manifest/결과 정규화/분석·시각화/로그/검증을 수행하고, 승인된 CPU 실행과 Solar 비교 실험을 기록했습니다. OpenCode API 인증정보는 읽거나 로그에 쓰지 않았습니다.
- 사용자가 코딩 에이전트 기능을 독립적으로 어느 정도 수행할 수 있는지는 프로젝트 대리 실행으로 증명되지 않으므로 숙련도 체크는 사용자가 직접 표시해야 합니다.

## ⑥ 학습 성찰에 사용할 근거 사례

- 실제 모델 경로/조건 순위는 특허와 화학 구조를 대조해야 해석할 수 있었고, 순위 점수는 수율이나 실험 증거가 아니었습니다.
- 수율 모델도 학습한 반응 클래스, 데이터셋, checkpoint에 적용되는지 먼저 확인해야 했습니다. 공식 benchmark를 재현한 것과 새 타깃의 수율을 검증한 것은 다른 결과였습니다.
- EPI Suite `ESTIMATED` 응답은 측정값이 아니며, 합성 온도·용매·정제 조건을 단독으로 결정할 자료로 쓰지 않았습니다. ASKCOS 일부 온도 단위도 원 응답에서 확인되지 않아 단위를 추측하지 않았습니다.
- Solar reasoning 비교는 동일 입력의 n=1 소규모 확인이어서 보고서 품질 전체를 일반화하지 않았습니다. OpenCode가 checker를 잘못 호출한 사례로, 생성 후 파일 존재 확인과 CLI 필수 인수 검증이 필요함을 확인하였습니다.
- Skill과 manifest는 절차와 상태구분을 반복 가능하게 했지만, manifest 통과가 과학적 타당성 또는 전체 모델 재현을 증명하지는 않았습니다.
- 인용·출처·원본 해시·실행 상태를 남기고, 미실행/실패/시뮬레이션을 숨기지 않는 방식으로 AI 결과의 범위와 윤리를 기록하였습니다.

개인적인 감정이나 실제 체감은 대신 작성하지 않았습니다. 사용자는 위 근거 중 본인의 실제 학습 경험과 일치하는 항목만 선택해 자기 말로 보완해야 합니다.

## ⑦ 코딩 에이전트 숙련도 체크를 위한 증거

아래는 프로젝트 안에서 확인된 작업 사실이지 사용자의 개인 숙련도 판정이 아닙니다. HACL 원 양식의 체크박스는 비워 둡니다.

| 평가 항목 | 프로젝트에서 확인된 사실 | 사용자 체크 |
|---|---|---|
| 코딩 에이전트 설치 | `codex-cli 0.177.4` 설치 명령의 버전 결과를 확인했습니다. 사용자가 설치했는지 여부와 직접 수행 역량은 별도 확인되지 않았습니다. | 사용자 기입 |
| 여러 모델 연결 이해 | OpenCode에서 Solar Pro 4/Mini 4.5 비교 요청을 실행했습니다. Pi/Feynman 설치 및 목록 확인은 실제 API 연결/추론이 아닙니다. | 사용자 기입 |
| GitHub 프로그램 설치 요청 | 6개 공식 source repository clone과 모델 환경 준비 요청/기록이 있습니다. 기존 data-mining 프로젝트를 만지지 않았습니다. | 사용자 기입 |
| 실행 결과 검증 | OpenCode에서 Solar Pro 4 max 최종 보고서 생성을 시도하고 manifest를 확인했습니다. checker 인수 누락을 수정했으며, 제출물이 아닌 fixture 세 경우로 중단 게이트 및 전체 변환 경로를 검증했습니다. | 사용자 기입 |
| Skill 작성·수정 | canonical Skill 및 supporting code를 Codex 에이전트가 작성/수정하였습니다. 사용자가 직접 Skill 코드를 작성했는지는 확인되지 않았습니다. | 사용자 기입 |

## 제출 전 보완/사용자 확인 목록

- HWPX 원 양식 파일을 제공하거나 별도 위치에서 찾아 이 초안의 7개 항목/체크 형식을 맞춥니다.
- 과거 준비 단계에는 최종 산출물이 없었으나, 2026-12-16 사용자가 보고서를 생성하고 12쪽 형식 검증을 완료하였습니다. 사후 내용 오류와 다음 조치는 아래 “최종 보고서 생성 후 추가 기록”에 갱신하였습니다.
- HACL의 개인 정보, 자가평가 체크박스, 본인만 기술할 학습 성찰, 최종 확인/날짜/서명을 사용자가 직접 기입합니다.
- 제출 시점에 GitHub 링크와 원격 SHA, 제출하는 문서 형식을 다시 확인합니다.

## 최종 보고서 생성 후 추가 기록 (2026-12-16)

- 사용자는 OpenCode 1.19.6에서 Solar Pro 4 max를 선택하고 최소 프롬프트 `skill/ 폴더의 지침에 따라 최종 보고서를 작성해 줘.`를 입력하여 최종 보고서를 생성하였습니다. 프로젝트 대화에서 실행 문구와 성공을 사용자가 확인하였습니다.
- 세 파일이 실제 존재합니다: `report/metoprolol_final.md` (35,946 bytes), `.docx` (236,404 bytes), `.pdf` (745,819 bytes). SHA-256은 `logs/final_report_quality_audit_2026-12-16.md`에 기록하였습니다.
- 성공 세션 metadata: `upstage/solar-pro4`, `max`, session `ses_d8249db71ffeLccnC5jP3sncez`, 입력 206,842 / 출력 14,927 / reasoning 6,799 / cache-read 3,998,400 tokens, 표시 비용 `$0.3280278`, 315.948초. 별도 provider telemetry로 확인 가능한 API request count 및 실제 청구액은 미확인입니다.
- `validate_report_package.py`는 PDF 12쪽(제한 20쪽), 4개 이미지, 21개 표, 178개 문단으로 `passed: true`를 반환하였습니다. 이는 형식 검증이며 내용상 정확성 검증과 구분합니다.
- 의미 기반 감사에서 수치 주장을 AiZynthFinder raw output, ASKCOS raw response, Parrot output, Yield-BERT/DRFP 별도 benchmark, US6252113B1, MOPAC summary, EPI Suite response/analysis 및 reasoning logs와 대조하였습니다. `check_numbers.py`는 235개 숫자를 검사하고 183개를 근거 없음으로 표시하였습니다. 그중 22개는 절/표 번호, 8개는 명령·절차·제한 수치이며, 나머지는 checker의 제한된 evidence root, 부호/쉼표 정규화, 또는 의미·단위 판별 부재와 연관되었습니다. 원천 자료에서 의미·단위·대상·단계까지 대조한 수치 불일치는 발견하지 못했습니다. Checker exit 1을 통과로 표시하거나 우회하지 않았으며 자동 `finalize_report.py`는 실패 상태로 남습니다. 상세 분류와 한계는 품질 감사 로그에 기록하였습니다.
- 중대 내용 오류: AiZynth 경로 SMILES `O=C(OO)c1cccc(Cl)c1`에 보고서가 “chloroacetic acid peroxide”라고 잘못 이름 붙였습니다. 이는 chloroperoxybenzoic acid 계열 구조이며 이름과 구조가 불일치합니다. OpenCode 추론 미실행이라는 문장과 최종 PDF 미렌더 문장도 실제 생성 상태와 모순됩니다. 6개 모델의 공식 저장소 URL 역시 최종 보고서에서 빠졌습니다. 본 감사자는 보고서 본문을 수정하지 않았습니다.
- Skill에는 구조-이름 확인, 공식 저장소/원문 링크, 현재 산출물 상태 확인, 숫자 checker의 범위와 실패 처리 규칙을 보완하였습니다. 이 감사 단계에서 추가 Solar API를 호출하지 않았습니다.
- 제출 준비 판정은 `NOT READY`입니다. 사용자는 수정된 Skill로 Solar Pro 4 max 보고서를 재생성하고 재감사해야 하며, HACL 양식의 기본정보·체크박스 자기평가·최종 확인·서명도 직접 확인해야 합니다.


## 2026-12-16 사전 재생성 보완 및 검증

- **도구/사용:** Codex 코딩 에이전트가 SKILL.md, validate_report_content.py, check_numbers.py, finalize_report.py, evidence manifest와 fixture 테스트를 검토·수정하였습니다. Solar API를 추가 호출하지 않았으며 모델 설치/실험도 하지 않았습니다.
- **사용자 입력:** 최종 보고서 품질 감사에서 발견한 항목을 반영하고 최소 프롬프트 재생성 준비를 요청하였습니다. 최종 보고서 본문은 수정하지 말라고 명시하였습니다.
- **수정 내용:** 이름과 SMILES 같은 행 확인, 역합성 R 단계와 특허 순방향 F 단계 crosswalk, 미검증 epichlorohydrin 경로 차단, 여섯 모델 공식 URL/branch/commit/version 필수화, 오래된 실행 상태 및 읽기 어려운 명령 블록 검사, alias 인용에 연결된 의미·단위·물질·단계 수치 검사를 추가하였습니다. 기존 Solar 산출물은 report/archive/preaudit_2026-12-16/에 보존하고 SHA-256 manifest와 대조하였습니다.
- **검증:** Python 구문 검사 및 fixture 기반 파이프라인을 수행하였습니다. fixture는 정합한 값 통과, 같은 숫자라도 물질·단위·단계가 다른 주장 거부, 인용 없는 숫자 거부, 1쪽 DOCX/PDF 변환, Edge 출력, 패키지 validator를 통과하였습니다. 제출용 Markdown의 SHA-256은 테스트 전후 동일하였습니다. 자세한 결과는 logs/final_report_quality_audit_2026-12-16.md와 skill/synthesis-report/scripts/test_finalize_report_pipeline.py에 기록하였습니다.
- **기존 보고서 검사:** 기존 Markdown의 정적 검사는 물질-구조 표 누락, 공식 저장소 출처 누락, 단계 crosswalk/R3 설명 누락, 상태 문구 및 명령 형식 문제를 찾아 실패하였습니다. 숫자 감사도 문장별 근거 alias 인용이 없어 실패하였습니다. 이는 자동으로 확인되지 않은 주장이지, 그 수만큼 과학적 오류가 확인되었다는 뜻은 아닙니다. 실패를 무시하거나 우회하지 않았습니다.
- **역할:** 사용자는 감사 지침과 Solar 재생성 금지 경계를 정하였습니다. Codex는 지원 코드와 재현 지침을 보완하고 fixture에서 검증하였습니다. Solar Pro 4는 이 단계에서 사용하지 않았습니다.
- **한계/다음 단계:** fixture 통과는 실제 보고서의 통과를 뜻하지 않습니다. 현재 OpenCode Solar Pro 4 max 세션이 정확한 최소 프롬프트 승인으로 새 보고서를 작성하고 통합 finalizer 및 PDF 20쪽 이하 검증을 같은 세션에서 완료해야 합니다. 이 지침 수정은 아직 그 생성/검증이 완료되었다는 뜻이 아닙니다. HACL 양식의 개인정보, 숙련도 체크, 자기 성찰 및 서명은 사용자가 확인해야 합니다.


## 2026-12-16 현재 세션 보고서 작성 지침 충돌 수정

- **도구/세션:** OpenCode 1.19.6에서 사용자가 현재 모델을 Solar Pro 4 max로 선택하고 최소 프롬프트를 입력하였다고 보고하였습니다. 이번 문제에 대한 사용자의 설명 외에 해당 시도의 세션 ID, 토큰/비용 telemetry 또는 전체 출력 로그는 확인하지 못하였습니다.
- **실패 내용:** 사용자 보고에 따르면 Solar가 보고서를 직접 작성하지 않고 재실행 및 추가 승인을 요청하였습니다. 해당 시도에서 새 본문이 생성되었는지는 독립적인 세션 기록으로 확인하지 못하였습니다.
- **원인 분석:** 프로젝트 지침 사이에 Solar 보고서 생성 전 별도 사용자 승인을 요구하는 문구와 “사용자가 나중에 재실행”하라는 문구가 남아 있었습니다. Skill은 검증 실패 시 멈추고 사용자의 새 Solar 승인을 기다리도록 하였고, 동시에 보고서 작성/검증을 요구하였습니다. 이 충돌 때문에 현재 세션의 요청을 완료 승인으로 인식하지 못할 여지가 있었습니다.
- **수정:** AGENTS.md 및 canonical SKILL.md에 현재 OpenCode Solar Pro 4 max 세션이 직접 작성·저장·변환·검증하는 주체임을 명시하였습니다. 정확한 최소 프롬프트 자체를 이번 보고서 작성 승인으로 규정하고, Codex에만 Solar API 금지가 적용됨을 분리하였습니다. 검증 실패 시 Solar가 인용된 근거를 확인해 자기 초안만 보정하고 최대 2회 재검증하도록 하였습니다. 별도 실행/승인, 근거 수정·조작 및 무한 반복은 금지하였습니다.
- **관련 지침 동기화:** OpenCode 설정에는 기존처럼 ./skill Skill discovery만 두고 모델 기본값은 추가하지 않았습니다. 활성 모델은 사용자가 선택한 Solar Pro 4 max입니다. README, PROJECT_PLAN, PROGRESS 및 제출 색인의 실행 주체/남은 단계 문구도 같은 승인 규칙으로 맞추었습니다. 이전 준비도 감사 문서는 역사적 스냅샷이라고 표시하였습니다.
- **역할 및 제한:** 사용자는 지침 충돌과 원하는 실행 방식을 지시하였습니다. Codex는 운영 지침과 HACL 근거를 갱신하였으며 Solar API를 호출하거나 Solar 작성 보고서 본문을 수정하지 않았습니다. 새 모델 설치·실험·검증 기능 추가는 하지 않았습니다.
- **한계:** 사용자가 보고한 실패 시도에 대한 별도 telemetry가 없어 요청 횟수, 비용, 정확한 종료 시점은 미확인입니다. 이번 수정은 현재 프롬프트와 같은 세션 실행 절차의 명확성을 높였지만 Solar 세션의 향후 도구 실행 성공을 대신 입증하지 않습니다.

## 2026-12-16 Solar API 한도 및 최신 원고 변환·검증

- **사용자 보고:** OpenCode Solar Pro 4 max 최소 프롬프트 재생성 중 API request limit에 도달하여 실행을 중단하였습니다. 해당 제한 이벤트의 OpenCode session ID, 응답 원문, 토큰/비용 telemetry는 별도 증거로 확인할 수 없으므로 사용자 보고로 기록하였습니다. Codex는 추가 Solar API를 호출하지 않았습니다.
- **최신 원고 보존:** `report/metoprolol_final.md`는 UTF-8, 48,684 bytes, SHA-256 `2c83555937c09af973fcb4306ce384df19628f7a28fc0695a5273b17c3bdb4cb`였습니다. 같은 바이트의 백업을 `report/archive/api_limit_2026-12-16/metoprolol_final_partial.md`에 만들었고 manifest에서 두 해시 일치를 확인하였습니다. 사용자 추정 48,643 bytes와 달랐으나 디스크의 실제 크기를 기록하였습니다.
- **내용 확인:** 현재 Markdown의 static content audit은 `passed`, 6개 모델·7개 화학 정체성·9개 단계 대응·필수 출력 존재를 확인하였습니다. 직접 확인한 항목은 peroxybenzoic acid 시약명, AiZynth R 단계와 특허 F 단계 crosswalk, 미검증 R3 분기 표기, 공식 6개 저장소 URL, SynthEx 오프라인 시뮬레이션과 미실행 라이브 추론의 구분입니다. 보고서 본문을 직접 수정하지 않았습니다.
- **이전 파생 파일:** 변환 전 DOCX/PDF는 `report/archive/preaudit_2026-12-16/`의 파일과 각각 SHA-256이 같아 최신 Markdown보다 이전 버전임을 확인하였습니다.
- **DOCX 변환 실패/해결:** 기존 `md_to_docx.py` 직접 실행은 표 3개에서 헤더 5열에 비해 행이 6열로 파싱되어 `IndexError: tuple index out of range`로 중단하였습니다. citation pipe가 표 열로 잘못 파싱된 형식 문제였습니다. 원본 Markdown과 변환 스크립트는 수정하지 않았습니다. `.cache/final_report_conversion/metoprolol_final_render.md` 임시 변환본에서 넘친 셀을 마지막 열에 합치고 이미지 경로만 절대 경로로 바꿔 기존 변환기를 호출하였습니다. 텍스트 내용은 제거하지 않았습니다.
- **파생 파일 결과:** Edge PDF도 동일한 임시 변환본에서 생성하였습니다. `report/metoprolol_final.docx`는 239,188 bytes, SHA-256 `d9c482a796248b9c3cfb1973eb61b430af2c190e3ec1b1017fda9daa09261819`; PDF는 814,073 bytes, SHA-256 `1163eb61644a3bdd74067a290b435b1a3c6b09cd5889ea38f29dc164521b9bdb`입니다. `validate_report_package.py --max-pages 20 --require-visuals`는 `passed: true`, PDF 10쪽, 이미지 4개, 표 22개, 문단 191개를 반환하였습니다.
- **시각 점검:** PDF 10쪽 전체 contact sheet와 1·2·7·10쪽 고해상도 래스터를 확인하였습니다. 빈 페이지, 눈에 띄는 잘림/글자 대체문자, 누락된 구조 이미지는 관찰하지 않았습니다. 표·원자료 인덱스가 많은 페이지의 본문 글씨는 조밀하므로 PDF를 확대해 읽어야 합니다. pypdf 추출에서도 10쪽 모두 텍스트가 있었고 Unicode replacement character는 없었습니다. PDF 직접 Edge screenshot 시도는 기존 Edge pipe 충돌로 파일을 만들지 못했습니다. 시스템 Python의 설치된 PyMuPDF로 페이지 이미지를 렌더링해 시각 점검을 마쳤습니다.
- **최신 수치 검사:** 이전 `logs/final_report_numeric_audit.json`은 원고보다 먼저 작성되어 archive에 보존한 뒤, 현재 원고 대상으로 `check_numbers.py --report report/metoprolol_final.md --dir results/metoprolol --manifest skill/synthesis-report/inputs/solar_report_evidence_manifest.json --project-root . --audit-json logs/final_report_numeric_audit.json`를 실행하였습니다. 종료 코드 1, 303 주장 중 197 verified/106 failed, 96 procedural/metadata 행 제외, manifest 오류 0입니다. 겹칠 수 있는 실패 분류는 unit/dimension 46, molecule context 55, reaction stage 39, measure semantics 12, cited value not found 7, citation absent 5입니다. 실패를 통과로 바꾸지 않았습니다.
- **수치 실패 분류:** 실패 사례에는 분자량 단위 탐지 오류, 이름/SMILES의 행 번호, 화학식·SMILES/원자 인덱스, `R1–R3/F1–F2`, 버전·commit, 부정 문장에서 “0이 아님”, `2.877…×10⁻⁷`의 지수 `10`, NIST 389.2–390 K의 °C 환산값 116.05–116.85, 프로젝트의 20쪽 조건을 model_versions alias에서 찾으려 한 경우 등이 있습니다. 특허 work-up의 pH 13, EPI raw response의 증기압, Solar Pro 4 max reasoning 1,055는 원자료/실행 로그에 대응하는 것을 확인하였습니다. 현재 보고서에서 확인한 1,055는 `pro4_max.validation.json`의 reasoning_tokens 1,055와 일치합니다. 과거 사전 생성본에 대한 수치 JSON이 1,926을 표시한 것은 최신 문서가 아닌 이전 상태 검사였음을 구분하였습니다.
- **미해결/제출 판정:** 106건 전체에 대해 자동 checker가 의미상 오탐이라고 증명한 것은 아닙니다. 일부는 출처 alias/단위 변환/절차 숫자 문제이고, 현재 `check_numbers.py`는 실패 상태이며 통합 finalizer 기준 수치 검증 통과는 아닙니다. 따라서 형식상 PDF 제출본은 생성되었지만, 수치 검증까지 완료된 제출 패키지라고 판정하지 않았습니다. 추가 Solar 호출이나 원고 본문 수정을 하지 않았습니다.
- **근거 파일:** `logs/final_report_content_audit.json`, `logs/final_report_numeric_audit.json`, `logs/archive/final_report_numeric_audit_pre_latest_md_2026-12-16.json`, `report/archive/api_limit_2026-12-16/manifest.json`, `report/archive/api_limit_2026-12-16/metoprolol_final_partial.md`, `report/metoprolol_final.docx`, `report/metoprolol_final.pdf`, `.cache/final_report_visual_review/`.- **검사기 상태 한계:** 수치 검사를 다시 실행할 때 `skill/synthesis-report/scripts/check_numbers.py`에 기존 미커밋 차이가 존재하였습니다. 이 감사 단계에서는 해당 스크립트를 수정하지 않았고 변경 작성 주체도 독립 확인하지 않았습니다. 따라서 기록된 106건 실패 결과는 검사 시점의 작업 트리 버전에 대한 결과이며, 현재 Git HEAD의 깨끗한 clone에서 동일하게 재현된 검증으로 표시하지 않습니다. 작업 트리의 다른 debug 스크립트는 사용하거나 제출 목록에 포함하지 않았습니다.
## 2026-12-17 — 최종 재현성 결함 보완

- **도구/역할:** Codex가 `check_numbers.py`, Markdown 변환기, fixture 및 Skill 안내를 점검·수정하였습니다. Solar API나 모델을 호출하지 않았고 최종 보고서 문장을 편집하지 않았습니다.
- **사용자 요청 요약:** 감사에서 분류한 checker 오탐/근거 형식, ASKCOS·Parrot WSL 명령, canonical Markdown 변환 재현성만 최소 수정하고 회귀검증하였습니다.
- **근거:** `logs/final_submission_audit_2026-12-17.md`, `logs/numeric_checker_reproducibility_fix_2026-12-17.md`, `logs/final_report_numeric_audit_repro_fix_2026-12-17.json`, `skill/synthesis-report/scripts/check_numbers.py`, `skill/synthesis-report/scripts/test_finalize_report_pipeline.py`, `skill/synthesis-report/SKILL.md`, `skill/synthesis-report/scripts/md_to_docx.py`, `skill/synthesis-report/scripts/md_to_edge_pdf.py`.
- **검증:** fixture pipeline 통과(잘못된 값·단위·물질·단계는 실패, 올바른 K/°C 환산은 통과), Skill 13/13, manifest 75개 검사 오류 0, 기존 report hash 불변을 확인하였습니다. 실제 보고서는 263개 수치 주장 중 258개가 근거 확인되고 5개 인용 문제가 남아 checker exit 1을 유지하였습니다. 보고서/DOCX/PDF는 수정하지 않았습니다.
- **변환 확인:** fixture의 표 인용·이미지·코드 블록·화학 기호와 20쪽 제한을 확인하였습니다. canonical Markdown 임시 변환본은 11쪽이었으며 기존 제출 10쪽 PDF는 보존하였습니다. ASKCOS bash 문법 및 Parrot help 확인은 실제 모델 추론이 아닙니다.
- **실패/개선:** 21쪽 fixture 검사 재호출에서 PowerShell 경로 오타가 한 번 발생하였으나 경로 수정 후 21>20 제한 차단을 확인하였습니다. 첫 WSL 경로 변환 표현도 PowerShell의 역슬래시 처리로 실패하여 slash 정규화 후 명령을 바로잡았습니다. 두 오류는 기록했으며 추론/제출 산출물에 영향이 없었습니다.
- **남은 한계:** 현재 Markdown의 5개 인용 alias/누락 문제는 본문 편집 금지로 미수정이며, Solar Pro 4 max 재생성 후 checker 통과가 필요합니다. 세부 항목은 위 재현성 기록에 있습니다.
## 2026-12-18 — Solar 최종화 미완료 및 검증 중단

- **도구/역할:** 사용자는 Solar Pro 4 max가 최소 프롬프트로 최신 Markdown을 작성했으나 최종 검증 전에 종료했다고 보고하였습니다. Codex는 API를 호출하거나 보고서 본문을 수정하지 않고 백업·감사·검증만 수행하였습니다.
- **확인된 산출물:** `report/metoprolol_final.md` 49,724 bytes, SHA-256 `ea68fcb7a350df61bc1e34a86ee5fe6c37666e5f6a7bb0be26870060b5bb8c8b`. 기존 DOCX/PDF는 2026-12-16 버전이어서 최신 Markdown과 별도임을 확인하고, 세 파일을 `report/archive/2026-12-18/pre_validation_20261218_201928/`에 복사하여 manifest와 함께 보존하였습니다.
- **검증 결과:** `validate_report_content.py`는 오류 0으로 통과하였습니다. 최신 Markdown의 checker는 269개 주장 중 267개를 확인하였으나 2개 정책 숫자 인용 누락 및 reasoning telemetry missing source 1건으로 실패하였습니다. 통합 finalizer는 이 수치 감사에서 exit 1로 멈춰 DOCX/PDF 변환과 페이지 검증을 진행하지 않았습니다.
- **이전 파일 확인:** 기존 DOCX/PDF package 검사는 통과하였으며 기존 PDF는 10쪽, 이미지 4개, 표 22개, 문단 191개였습니다. 이는 최신 Markdown 결과가 아닙니다.
- **재현성 결함:** 최신 Markdown의 ASKCOS/Parrot 명령에 `<user>`, `<parrot-env>`, `<reviewed-reaction.txt>`가 남고 AiZynthFinder/finalizer PowerShell 블록은 `^` 줄 연결을 사용하여 복사 실행할 수 없습니다. 이번에는 해당 모델 명령을 실행하지 않았습니다.
- **API 사용량:** 오늘 Solar 실행의 session ID, token usage, API 횟수 및 비용 telemetry는 작업 폴더에서 확인되지 않았습니다. 사용자가 보고한 Solar 실행 사실과 관측되지 않은 telemetry를 구분하였습니다.
- **상세 증거:** `logs/report_validation_interrupted_2026-12-18.md`, `logs/final_report_content_audit_2026-12-18_post_solar.json`, `logs/final_report_numeric_audit_2026-12-18_post_solar.json`, archive manifest.
- **한계/결론:** 최신 Markdown과 기존 10쪽 DOCX/PDF는 서로 다른 버전입니다. 기존 패키지는 구조적 fallback이나 이전 감사 이슈가 남아 있고, 최신 버전은 finalizer 실패 및 명령 placeholder 때문에 제출용 완성 패키지가 아닙니다. Codex는 Solar-authored prose를 변경하거나 실패를 무시하지 않았습니다.
