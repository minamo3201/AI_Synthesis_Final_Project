# 교수님 확인용 프로젝트 파일 안내

이 문서는 제출 자료의 위치를 빠르게 찾기 위한 색인입니다. 원본 자료나 결과를 이동·이름 변경하지 않았습니다.

## 프로젝트 지침과 실행

| 자료 | 경로 | 설명 |
|---|---|---|
| 프로젝트 지침 | `AGENTS.md` | AI 작업 범위, 증거 및 재현 규칙, 보고서 생성 순서, HACL 갱신 규칙 |
| 현재 상태/계획 | `PROGRESS.md`, `PROJECT_PLAN.md` | 완료·미완료 작업과 다음 제출 절차 |
| GitHub 개요 | `README.md` | 모델 출처/버전, 실행 범위, 현재 보고서 상태 및 기본 실행 명령 |
| canonical Skill | `skill/synthesis-report/SKILL.md` | 물질 입력, evidence 읽기, 엄격한 상태 구분, Solar Pro 4 보고서 지침 |
| 모델·보고서 코드 | `skill/synthesis-report/scripts/` | 독립 실행기, 결과 정리/분석, 입력/페이지 검증, 보고서 변환 |
| 고정 환경 | `skill/synthesis-report/environments/` | 모델/하네스/문서 환경 파일과 lock |
| 모델/근거 manifest | `results/metoprolol/model_versions.json`, `results/metoprolol/normalized/evidence_index.json`, `skill/synthesis-report/inputs/solar_report_evidence_manifest.json` | 모델 identity, 결과 상태, 제출 근거 경로 |

## 모델 결과와 화학 근거

| 자료 | 경로 |
|---|---|
| Metoprolol 실제 합성 경로 검색 | `results/candidate_screening/metoprolol/`, `results/metoprolol/` |
| ASKCOS 실제 CPU 조건 추론 | `results/model_smoke_tests/askcos/` |
| Parrot 실제 CPU 조건 순위 | `results/candidate_screening/parrot_candidate_conditions_2026-12-15*` |
| SynthEx simulated offline demo 및 live inference 미실행 사유 | `results/model_smoke_tests/synthex_wsl_demo_2026-12-15/`, `logs/synthex_demo_2026-12-15.md` |
| Yield-BERT/DRFP 별도 benchmark (Metoprolol 예측 아님) | `results/yieldbert_reference_dataset/`, `results/drfp_reference_dataset/` |
| 특허/모델 조건 비교 | `report/metoprolol_model_patent_comparison_2026-12-16.md`, `results/metoprolol/` |
| MOPAC PM7 원본·요약·좌표 | `results/mopac_metoprolol/`, `report/mopac_metoprolol_2026-12-15.md` |
| EPI Suite BP/MP estimate와 측정 참고값 비교 | `results/epi_suite_route_materials/` |
| Discovery Studio 입력, 이미지 및 사용범위 | `results/metoprolol/figures/metoprolol_DS_*`, `results/metoprolol/discovery_studio_visualizer_analysis.md` |
| RDKit/FreeSASA static site exposure proxy | `results/metoprolol/reactive_site_accessibility/` |
| Solar reasoning 실험 점수/그래프 | `report/solar_reasoning_comparison_2026-12-16.md`, `report/solar_reasoning_comparison_2026-12-16.png`, `logs/solar_reasoning_comparison_2026-12-16/` |
| 실행, 실패, 원인 및 보완 | `logs/` 전체; 특히 `logs/solar_final_report_failure_2026-12-16.md` |

## 이미지, 예시 자료와 제출물

- `results/metoprolol/figures/`에는 Discovery Studio 원본 캡처, 검증 사본, 여백 정리본 및 기존 구조 그림이 함께 있습니다. `*_report.png`는 문서 배치용 파생 이미지이고 원본을 대체하지 않습니다.
- `logs/pdf_fixtures/`와 `.cache/report-pipeline-fixture-*/`의 테스트 문서는 renderer/검증기 확인용 synthetic fixture입니다. 프로젝트 결과나 최종 보고서가 아닙니다. `.cache/`는 `.gitignore` 대상입니다.
- 교수님 예시의 추출본은 로컬 `reference/ai_synthesis_final_project_example/`에 보존되어 있고 Git에 올리지 않습니다. 원본 ZIP과 `AI 검증로그 양식_코딩에이전트용.hwpx` 파일은 현재 프로젝트/추출 폴더에서 찾지 못했습니다. 예시의 Propranolol 결과를 Metoprolol 실행 결과로 인용하지 않습니다.
- 최종 파일은 `report/metoprolol_final.md`, `report/metoprolol_final.docx`, `report/metoprolol_final.pdf`이며 실제 생성되어 있습니다. PDF 12쪽 및 패키지 형식 검증은 통과했습니다. 내용 감사에서 제출 전 수정이 필요한 중대한 오류를 발견했으므로 현재 상태는 **NOT READY**입니다. 오류, 해시와 수정 경로는 `logs/final_report_quality_audit_2026-12-16.md`를 참조합니다. 보고서 문안은 직접 수정하지 않았으며 수정된 Skill로 Solar Pro 4 max가 재생성해야 합니다.
- HACL 기록 준비물은 `logs/HACL_AI_verification_evidence.md`와 `logs/HACL_AI_verification_draft.md`입니다. 기본정보, 경험에 대한 개인 진술, 숙련도 자기평가, 최종 확인과 서명은 사용자가 직접 보완합니다.

## 최종 보고서 감사 기록

사용자는 OpenCode Solar Pro 4 max에서 `skill/ 폴더의 지침에 따라 최종 보고서를 작성해 줘.`를 입력하여 세 파일을 생성했습니다. PDF 12쪽, 이미지 4개, 표 21개, 문단 178개이며 validator가 통과했습니다. 의미 감사에서 AiZynth 경로 SMILES와 시약명이 일치하지 않는 오류, OpenCode/PDF 상태를 잘못 설명한 문장, 공식 모델 URL 누락이 발견되어 제출을 보류합니다. 숫자 checker가 표시한 183건은 자료 의미와 단위별로 별도 감사했으나 checker exit 1 자체는 성공으로 간주하지 않았습니다. 추가 Solar API 호출은 하지 않았습니다.

## Git 제출 범위

프로젝트 코드, Skill, logs, 결과 JSON/CSV, 그림, manifest 및 보고서 문서는 Git 추적 대상입니다. 외부 `models/` clone, 교수님 예시 자료 `reference/`, 가상환경, credentials, 대용량 weight/training data는 `.gitignore`로 제외합니다. 최종 보고서가 생성되면 20쪽 검증 성공 전에 제출 완료로 표시하지 않습니다.


## 2026-12-16 pre-regeneration status update

The previously generated Solar Pro 4 max MD/DOCX/PDF are preserved as unapproved comparison originals in report/archive/preaudit_2026-12-16/. They are not the submission version. The new static and numeric audit tools correctly reject the prior report for the issues listed in logs/final_report_quality_audit_2026-12-16.md. The exact minimal OpenCode prompt authorizes the active Solar Pro 4 max session to regenerate the report and run the integrated finalizer in that same session; do not request another approval or launch. Only newly validated files may be submitted. Fixture conversion success is not actual report validation.


## 제출물 경로와 현재 사용 판정

- GitHub 프로젝트: https://github.com/minamo3201/AI_Synthesis_Final_Project
- 최신 보고서 파일: `report/metoprolol_final.md`, `report/metoprolol_final.docx`, `report/metoprolol_final.pdf`. Markdown SHA-256 `2c83555937c09af973fcb4306ce384df19628f7a28fc0695a5273b17c3bdb4cb`; PDF 10쪽, 패키지 validator 통과.
- 보고서 본문은 Solar Pro 4 max 작성 산출물입니다. 이번 재생성 중 API request limit에 도달했다는 사용자 보고가 있었고 별도 telemetry는 확인되지 않았습니다. 최신 Markdown static content audit은 통과했지만 numeric audit exit 1(303개 중 197 verified, 106 failed)입니다. 수치 검증 전체 통과로 표시하지 않습니다. 상세 분류는 `logs/final_report_api_limit_review_2026-12-16.md`를 참조하십시오.
- 기존 DOCX 변환은 표 인용 구분자가 여섯 번째 열로 파싱되어 실패하였습니다. 원본 Markdown을 수정하지 않고 ignored `.cache/final_report_conversion/`의 임시 변환본을 사용하여 새 DOCX/PDF를 생성했습니다. 임시 변환본은 제출 파일에 포함하지 않았으므로 재변환은 동일한 표 정규화 절차가 필요합니다.
- 필수 AI 검증 로그: `logs/HACL_AI_verification_draft.md`를 교수님 HWPX 양식에 옮긴 뒤 기본정보·체크박스·확인·서명을 사용자가 작성합니다. 근거 상세는 `logs/HACL_AI_verification_evidence.md`입니다.
- 비교용 구 보고서: `report/archive/preaudit_2026-12-16/` 아래 세 파일. 제출하지 않습니다.
- 제출 판단: PDF는 20쪽 제한과 형식 검증을 통과했으나, numeric audit이 실패 상태입니다. 이를 통과했다고 가장하지 말고, 제출 전 교수님이 요구한 QA 수준과 수치 checker의 실패를 확인합니다.