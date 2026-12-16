# AI 신약 유기합성학 기말 프로젝트

Metoprolol free base에 대한 합성 분석 보고서는 Solar Pro 4 max가 작성한 최신 Markdown에서 DOCX/PDF로 변환되었습니다. PDF는 10쪽이며 패키지 검사는 통과했습니다. 다만 최신 수치 checker가 303개 주장 중 106개를 실패 처리하여 전체 검증 완료로 간주하지 않습니다. 상세 감사와 제출 판단 근거는 `logs/final_report_api_limit_review_2026-12-16.md`를 참조하십시오.

## 교수님 요구 및 채점 기준

- 제출: GitHub 프로젝트와 최대 20쪽 DOCX 또는 PDF.
- 물질명과 SMILES를 받아 합성 경로·조건·수율 적용성을 조사하고 보고서를 구성하는 재사용 Skill.
- 모델 원본 출력, 버전·체크포인트·환경·입출력, 재현 명령, 실패와 한계를 기록한다.
- Solar Pro 4가 Skill을 사용해 최종 보고서 문장을 만든다. 최종 문장을 사람이 직접 편집하지 않는다.
- 배점: 합성 정보 다양성 30점, 보고서 가독성·화학 구조 이미지 30점, Skill 재현성 20점, 추가 분석 20점.
- 추가 분석 후보: OpenCode/Pi/Feynman 동일 Skill 비교, MOPAC, EPI Suite BP/MP 물성, Discovery Studio Visualizer 3D/접근성.

진행도와 갭은 [`report/score_coverage_audit_2026-12-16.md`](report/score_coverage_audit_2026-12-16.md) 및 [`report/final_skill_readiness_audit_2026-12-16.md`](report/final_skill_readiness_audit_2026-12-16.md)에 정리한다.

## 공식 모델 저장소 및 고정 커밋

| 역할 | 저장소 | 커밋 |
|---|---|---|
| 경로 | [AiZynthFinder](https://github.com/MolecularAI/aizynthfinder) | `21ff546d5f22331b078390a2f12dc04defc3f39c` |
| 경로 | [SynthEx, submission](https://github.com/schwallergroup/synthex/tree/submission) | `e4ff392ef0e9bdd58799922444901d6e76e5e6fd` |
| 조건 | [ASKCOS context_recommender](https://gitlab.com/mlpds_mit/askcosv2/context_recommender) | `d3422bf7681d6dd62abec214ac2ddbb319d6031f` |
| 조건 | [Parrot](https://github.com/wangxr0526/Parrot) | `0fb2325567e21011589641544e32427c8244e2a9` |
| 수율 | [rxn_yields / Yield-BERT](https://github.com/rxn4chemistry/rxn_yields) | `d9e6b87ce1b881978490d68bfc00021e3b48127a` |
| 반응 표현 | [DRFP](https://github.com/reymond-group/drfp) | `f3b713446a3c869d56d1f40ae4884e5ade796c83` |

개별 모델 상태, 체크포인트 및 입력/출력은 [`model_versions.json`](results/metoprolol/model_versions.json), 실행 파일 해시 인덱스는 [`evidence_index.json`](results/metoprolol/normalized/evidence_index.json)에 있다. 모델 결과의 실제성은 각 상태와 로그를 함께 확인한다. SynthEx의 offline demo는 모의 결과이고 Metoprolol live inference가 아니다. Yield-BERT 체크포인트는 Buchwald–Hartwig HTE 범위라 본 경로 반응에 적용하지 않았으며, DRFP는 단독 수율 모델이 아니다.

## 현재 분석 상태

- AiZynthFinder, ASKCOS, Parrot: Metoprolol 관련 실제 CPU 실행 자료가 있다. 경로 점수와 조건 순위 점수는 수율이 아니다.
- Yield-BERT, DRFP: 별도 공개 데이터셋 held-out benchmark가 있다. Metoprolol 단계 수율은 학습 범위가 맞지 않아 예측하지 않았다.
- 특허 [US6252113B1](https://patents.google.com/patent/US6252113B1/en): 실험 조건·보고 수율을 모델 추정과 구분했다.
- EPI Suite: Metoprolol 및 핵심 원료·중간체·용매의 web beta 추정 결과를 저장한다. 작은 분자에서 큰 편향이 관찰되어 값은 스크리닝 estimate로만 다룬다.
- MOPAC: 기존 PM7 출력과 geometry를 재사용한다. Discovery Studio 결과로 오인하지 않는다.
- OpenCode/Pi/Feynman: 설치와 Skill 검색/진단은 확인했으나 provider가 없어 LLM 기반 실행 비교는 미실행이다.

## 프로젝트 구조

```text
AGENTS.md, PROJECT_PLAN.md, PROGRESS.md   작업 지침·계획·현재 상태
skill/synthesis-report/SKILL.md            정식 재현 Skill
skill/synthesis-report/scripts/            입력, 모델 runner, 검증 및 변환 코드
skill/synthesis-report/environments/       모델별 환경 잠금 파일
skill/synthesis-report/inputs/             추적 가능한 SMILES 및 반응 입력
results/                                   실행 원본과 제출용 파생 결과·그림
report/                                    분석 기록, 감사표, 보고서 준비 파일
logs/                                      실행·오류·복구 과정
models/, reference/                        외부 클론/교수님 예시, Git 제외
.venv/, credentials, checkpoints           로컬 환경·비밀정보·대용량 자산, Git 제외
```

## 실행 방법

PowerShell, 프로젝트 루트에서.

```powershell
# 독립 evidence-pipeline 환경에 고정 패키지 설치
python -m venv .venv/repro-pipeline
.venv/repro-pipeline/Scripts/python.exe -m pip install -r skill/synthesis-report/environments/evidence-pipeline-windows-cpu.lock.txt
.venv/repro-pipeline/Scripts/python.exe -m pip check

# 다른 분자 입력 검증 및 빈 결과 workspace 작성(모델 추론은 하지 않음)
.venv/repro-pipeline/Scripts/python.exe skill/synthesis-report/scripts/prepare_target.py --name Aspirin --smiles 'CC(=O)Oc1ccccc1C(=O)O'

# Metoprolol 기존 raw 결과 해시 검증 및 표/그림 파생물 갱신
.venv/repro-pipeline/Scripts/python.exe skill/synthesis-report/scripts/build_metoprolol_evidence.py

# 핵심 원료·중간체·용매 EPI Suite web beta 요청(네트워크 필요)
.venv/repro-pipeline/Scripts/python.exe skill/synthesis-report/scripts/run_epi_suite_batch.py --input skill/synthesis-report/inputs/epi_suite_route_materials.csv --output-dir results/epi_suite_route_materials --timeout 60 --retries 2

# 보고서 숫자·DOCX/PDF 패키지 검사 명령
.venv/report-docx/Scripts/python.exe skill/synthesis-report/scripts/finalize_report.py --report report/metoprolol_final.md --dir results/metoprolol --docx report/metoprolol_final.docx --pdf report/metoprolol_final.pdf --max-pages 20 --edge-timeout 120 --settle-timeout 15
```

모델 실행은 모델별 격리 환경·weights·assets와 별도 runner가 필요하다. 해당 방법은 Skill과 환경 파일의 해당 모델 절에 기재하며, 이 위쪽 일반 입력 smoke는 실제 추론이 아니다. WSL Parrot과 ASKCOS 절차는 Ubuntu 24.04/Docker와 CPU 환경을 전제로 한다. SynthEx live 경로는 API credentials/provider를 요구하므로 현재 사용하지 않는다.

## 보고서 상태 및 제한

역사적 기록: 최초 Solar 산출물은 PDF 12쪽이었으며 사전 감사 archive에 보존했습니다. 현재 최신 DOCX/PDF 및 감사 상태는 아래 최신 절을 따릅니다.

## 데이터 및 보안

교수님 예시 추출본과 원본 ZIP, 외부 모델 clone, 환경, credentials, 모델 weight/학습 데이터는 Git에 올리지 않는다. `.gitignore`는 `models/`, `reference/`, `.venv/`, credential paths와 weight/data 확장자를 제외하고 제출용 코드, Skill, 로그, 구조/경로 그림, 결과표, 보고서 문서는 추적하도록 구성했다.

## 최종 제출 상태 및 재현 순서 (2026-12-16, 일부 사전 기록은 생성 전 상태)

- 이 절의 첫 두 bullet은 보고서 생성 전 사전 기록입니다. 최종 파일 상태는 아래 `최종 보고서 파일 및 감사 상태`를 기준으로 확인하십시오.
- 이전 OpenCode 시도에서 manifest 통과 후 `check_numbers.py` 필수 인수를 누락한 실패가 있었습니다. 이후 사용자가 최소 프롬프트로 최종 보고서를 생성했습니다. 과거 실패는 `logs/solar_final_report_failure_2026-12-16.md`에, 후속 생성의 별도 내용 문제는 `logs/final_report_quality_audit_2026-12-16.md`에 기록했습니다.
- OpenCode에서 짧은 프롬프트로 Skill을 실행할 수 있도록 기본 대상을 manifest의 Metoprolol로 정했습니다. 명시적으로 다른 물질을 입력하면 별도 입력/근거를 만들어야 하며 Metoprolol 실행 결과를 재사용하면 안 됩니다.
보고서 생성 절차는 위 재현 명령 및 `skill/synthesis-report/SKILL.md`를 참조하십시오. 최신 제출 파일은 아래 감사 상태에 기록되어 있습니다. 현재 자동 수치 감사가 실패하므로 `finalize_report.py` 전체 성공이나 완전 검증을 주장하지 않습니다.

```powershell
.venv/report-docx/Scripts/python.exe skill/synthesis-report/scripts/finalize_report.py --report report/metoprolol_final.md --dir results/metoprolol --docx report/metoprolol_final.docx --pdf report/metoprolol_final.pdf --max-pages 20 --edge-timeout 120 --settle-timeout 15
```

- AI 검증로그의 근거와 서술 초안은 `logs/HACL_AI_verification_evidence.md`, `logs/HACL_AI_verification_draft.md`에 있습니다. 개인 정보, 자가평가 체크박스, 최종 확인과 서명은 사용자가 직접 작성해야 합니다. 교수님 HWPX 원 양식은 프로젝트/예시 추출 경로에서 발견하지 못했습니다.
- 프로젝트를 교수님이 확인할 수 있도록 한 눈에 보는 증거 경로표는 `report/submission_file_index_2026-12-16.md`에 정리합니다. 예시 추출본은 참고 전용이며 우리 실행 결과로 인용하지 않습니다.
- 제출기한: 2026-12-21(월) 오전 9시. 필수 제출물은 GitHub 저장소, Solar Pro 4 작성 DOCX 또는 PDF(20쪽 이하), HACL AI 검증로그입니다.

## 최종 보고서 파일 및 감사 상태 (2026-12-16)

- 최신 `report/metoprolol_final.md`, `.docx`, `.pdf`가 존재합니다. Markdown은 48,684 bytes이며 API 한도 중단 상황에서 보존한 원고입니다. 새 DOCX/PDF는 이 원고를 바탕으로 만들었습니다. PDF 10쪽, 이미지 4개, 표 22개, 문단 191개이고 package validator `passed: true`입니다.
- 최신 Markdown에서 잘못된 시약명, R/F 단계 번호, 미검증 R3 경로, 공식 모델 URL 및 SynthEx 오프라인 데모와 라이브 추론 구분을 확인했습니다. Static content audit은 통과했습니다. 숫자 audit은 303건 중 197 통과, 106 실패(exit 1)이며 수치 검증 전체 통과는 아닙니다. 근거와 한계는 HACL 검증 로그에 기록했습니다.
- 역사적 기록: 이전 보고서에 대한 checker 결과는 235개 중 183개 표시였습니다. 현재 최신 Markdown의 별도 검사 결과는 303개 중 197 verified, 106 failed이며 아래 로그를 기준으로 판단합니다.
- 이전 정상 생성 세션(현재 API 한도 중단 시도와 별도): OpenCode 1.19.6, `upstage/solar-pro4` max; input 206,842, output 14,927, reasoning 6,799, cache-read 3,998,400 tokens; 표시 비용 $0.3280278, 315.948초. 이번 한도 중단 시도에는 별도 usage telemetry가 없습니다.
- HACL 근거 및 서술형 초안: `logs/HACL_AI_verification_evidence.md`, `logs/HACL_AI_verification_draft.md`. 개인정보, 자기평가 체크박스, 최종 확인/서명은 사용자가 직접 작성해야 합니다.


## 최신 재생성 결과와 검증 상태 (2026-12-16)

기존 사전 감사 산출물은 `report/archive/preaudit_2026-12-16/`에 보존하였습니다. 현재 `report/metoprolol_final.*` 파일은 최신 Markdown에서 생성한 제출 후보이며, 이전 버전과 혼동하지 않습니다. 패키지 형식 검사는 통과했지만 자동 수치 검사는 실패 상태로 남아 있습니다.

사용자가 OpenCode Solar Pro 4 max 재생성 중 API request limit으로 중단하였다고 보고했습니다. 최신 Markdown을 해시 백업하고 DOCX/PDF를 변환·검증하였습니다. PDF는 10쪽이며 static content audit과 package validator는 통과했으나 numeric audit exit 1(106/303 failed)입니다. 수치 검사 미통과를 감안해 제출 시 이 제한을 확인하십시오. 추가 Solar API 호출은 하지 않았습니다. 상세 결과는 `logs/final_report_api_limit_review_2026-12-16.md`와 HACL 로그를 따릅니다.

세부 수정 내역과 테스트 한계: logs/pre_regeneration_remediation_2026-12-16.md 및 logs/final_report_quality_audit_2026-12-16.md. HACL 증빙/서술 초안은 logs/HACL_AI_verification_evidence.md와 logs/HACL_AI_verification_draft.md에 갱신하였습니다.
