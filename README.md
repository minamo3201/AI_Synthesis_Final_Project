# AI 신약 유기합성학 기말 프로젝트

Metoprolol free base에 대해 합성 경로, 반응 조건, 수율 모델 적용성 및 추가 물성 분석을 재현 가능한 근거와 함께 비교한다. Solar Pro 4 max가 최소 프롬프트로 최종 보고서 세 파일을 생성했고 PDF 형식 검증(12쪽)은 통과했다. 사후 내용 감사에서 화학 구조명 오류, 현재 상태 문장 오류 및 공식 모델 URL 누락이 확인되어 제출 가능 상태는 **NOT READY**다. 세부 사항은 `logs/final_report_quality_audit_2026-12-16.md` 참조.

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

Solar Pro 4 max가 최종 Markdown을 작성했습니다. DOCX/PDF도 생성되었고 PDF 12쪽의 구조 검증이 통과했습니다. 단, 사후 과학·출처 감사에서 중대 오류가 발견되어 현재 제출물은 재생성 및 재검토가 필요합니다. 상세 상태는 아래 최신 감사 절을 따릅니다.

## 데이터 및 보안

교수님 예시 추출본과 원본 ZIP, 외부 모델 clone, 환경, credentials, 모델 weight/학습 데이터는 Git에 올리지 않는다. `.gitignore`는 `models/`, `reference/`, `.venv/`, credential paths와 weight/data 확장자를 제외하고 제출용 코드, Skill, 로그, 구조/경로 그림, 결과표, 보고서 문서는 추적하도록 구성했다.

## 최종 제출 상태 및 재현 순서 (2026-12-16, 일부 사전 기록은 생성 전 상태)

- 이 절의 첫 두 bullet은 보고서 생성 전 사전 기록입니다. 최종 파일 상태는 아래 `최종 보고서 파일 및 감사 상태`를 기준으로 확인하십시오.
- 이전 OpenCode 시도에서 manifest 통과 후 `check_numbers.py` 필수 인수를 누락한 실패가 있었습니다. 이후 사용자가 최소 프롬프트로 최종 보고서를 생성했습니다. 과거 실패는 `logs/solar_final_report_failure_2026-12-16.md`에, 후속 생성의 별도 내용 문제는 `logs/final_report_quality_audit_2026-12-16.md`에 기록했습니다.
- OpenCode에서 짧은 프롬프트로 Skill을 실행할 수 있도록 기본 대상을 manifest의 Metoprolol로 정했습니다. 명시적으로 다른 물질을 입력하면 별도 입력/근거를 만들어야 하며 Metoprolol 실행 결과를 재사용하면 안 됩니다.
- Solar-authored Markdown 생성 후 `finalize_report.py`는 필수 인수를 전달하여 내용/숫자 검사→DOCX→Edge PDF→구조/페이지 수 검사를 순서대로 수행합니다. 감사된 이전 보고서의 실패는 역사 기록이며, 현재 활성 Solar 세션은 이번 요청으로 승인되어 같은 세션에서 새 원고와 local checks를 처리합니다. 검사 실패를 우회하지 않고, Skill에 정한 최대 2회 근거 기반 자기 보정을 적용합니다.

```powershell
.venv/report-docx/Scripts/python.exe skill/synthesis-report/scripts/finalize_report.py --report report/metoprolol_final.md --dir results/metoprolol --docx report/metoprolol_final.docx --pdf report/metoprolol_final.pdf --max-pages 20 --edge-timeout 120 --settle-timeout 15
```

- AI 검증로그의 근거와 서술 초안은 `logs/HACL_AI_verification_evidence.md`, `logs/HACL_AI_verification_draft.md`에 있습니다. 개인 정보, 자가평가 체크박스, 최종 확인과 서명은 사용자가 직접 작성해야 합니다. 교수님 HWPX 원 양식은 프로젝트/예시 추출 경로에서 발견하지 못했습니다.
- 프로젝트를 교수님이 확인할 수 있도록 한 눈에 보는 증거 경로표는 `report/submission_file_index_2026-12-16.md`에 정리합니다. 예시 추출본은 참고 전용이며 우리 실행 결과로 인용하지 않습니다.
- 제출기한: 2026-12-21(월) 오전 9시. 필수 제출물은 GitHub 저장소, Solar Pro 4 작성 DOCX 또는 PDF(20쪽 이하), HACL AI 검증로그입니다.

## 최종 보고서 파일 및 감사 상태 (2026-12-16)

- `report/metoprolol_final.md`, `report/metoprolol_final.docx`, `report/metoprolol_final.pdf`가 존재합니다. 최소 프롬프트 기반 Solar Pro 4 max 생성은 성공하였고 Edge PDF는 12쪽으로 형식 검사를 통과하였습니다.
- 당시 내용 감사에서 mCPBA 계열 구조의 잘못된 시약명, OpenCode 실행 및 PDF 상태 관련 오래된 설명, 6개 공식 모델 URL 누락을 발견했습니다. 이 감사 기록은 보고서 본문을 수정하지 않았으며, 수정 지침은 최신 Skill에 반영했습니다. 현재 Solar 세션은 최소 프롬프트 승인으로 같은 세션에서 재작성·검증해야 합니다.
- 숫자 checker는 235개 중 183개를 표시하였습니다. 원천별 의미·단위 감사 요약과 checker의 범위 한계는 품질 감사 로그에 기록했습니다. checker 실패를 통과 처리하거나 우회하지 않았습니다.
- Solar 세션: OpenCode 1.19.6, `upstage/solar-pro4` max; input 206,842, output 14,927, reasoning 6,799, cache-read 3,998,400 tokens; OpenCode 표시 비용 $0.3280278; 315.948초. Provider request count와 청구서 금액은 미확인입니다.
- HACL 근거 및 서술형 초안: `logs/HACL_AI_verification_evidence.md`, `logs/HACL_AI_verification_draft.md`. 개인정보, 자기평가 체크박스, 최종 확인/서명은 사용자가 직접 작성해야 합니다.


## 최종 재생성 준비 상태 (2026-12-16 최신)

기존 Solar Pro 4 max 산출물은 사전 감사 비교용으로 report/archive/preaudit_2026-12-16/에 원본 해시와 함께 보존하였습니다. 현재 report/metoprolol_final.* 파일은 오래된 감사본이므로 제출하지 마십시오. 새 Skill과 검증 도구는 최소 프롬프트 기반 재생성 준비가 되었으며 Solar API는 이 보완 단계에서 호출하지 않았습니다.

현재 활성 OpenCode Solar Pro 4 max 세션에서 사용자가 입력한 최소 프롬프트 “skill/ 폴더의 지침에 따라 최종 보고서를 작성해 줘.”는 보고서 작성 및 로컬 검증의 승인입니다. Solar는 이 세션에서 직접 Markdown을 작성하고 finalizer를 실행합니다. 별도 OpenCode 실행이나 추가 사용자 승인을 요청하지 않습니다. 실패 시 같은 세션에서 근거에 따른 자기 초안 보정을 최대 2회까지 수행하며, 근거 조작·검사 우회는 금지합니다. Solar API 금지는 Codex 준비 작업에만 적용됩니다. DOCX/PDF 변환, 내용/수치 검사와 실제 PDF 20쪽 검증이 모두 통과해야 제출할 수 있습니다. 실행 명령과 절차는 skill/synthesis-report/SKILL.md를 따르십시오. Fixture 통과는 실제 보고서 통과가 아닙니다.

세부 수정 내역과 테스트 한계: logs/pre_regeneration_remediation_2026-12-16.md 및 logs/final_report_quality_audit_2026-12-16.md. HACL 증빙/서술 초안은 logs/HACL_AI_verification_evidence.md와 logs/HACL_AI_verification_draft.md에 갱신하였습니다.
