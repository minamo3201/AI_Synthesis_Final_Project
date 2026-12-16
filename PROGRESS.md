# PROGRESS.md

Updated: 2026-12-16 (Asia/Seoul)

## 현재 상태

최종 분석 대상은 사용자가 확정한 Metoprolol free base(입력 구조에 입체화학 지정 없음)이다. 모델 증거·그림·Skill·재현 및 문서 검증 파이프라인을 준비했다. Solar Pro 4 최종 보고서는 현재 지시에 따라 호출하지 않았다.

## 완료 및 검증한 작업

- 기존 AiZynthFinder, ASKCOS, Parrot, MOPAC 결과를 재사용했다. AiZynthFinder 4.4.1은 4개 경로를 반환했고 최상위 경로는 3단계, 말단 4개가 재고 표시를 받았으나 모든 반응 클래스는 `Unrecognized`였다. 재고 표시는 가용성 보증이 아니며 route score는 수율이 아니다.
- ASKCOS CPU 실제 추론은 두 반응에서 각각 조건 10개를 반환했다. Parrot CPU 실제 추론은 두 반응에서 각각 15개 순위 결과를 반환했다. 조건 순위 점수는 수율로 취급하지 않는다.
- US6252113B1 작업 예를 재검증했다. 1단계는 NaOH를 약 3시간에 걸쳐 넣고 약 50–60 °C로 가열, 1시간 더 교반 후 진공 증류하며 중간체 수율 약 80%(이론량), GC 순도 98%다. 2단계는 epoxide/isopropanol/isopropylamine 3–6 당량, 환류 2–5시간, Metoprolol base 약 95%(이론량), 순도 96%다. 이는 특허의 실험 보고값이다.
- EPI Suite web beta MPBPWIN v1.44로 중성 Metoprolol 실제 추정 요청 성공(HTTP 200). 선택 MP 116.1546 °C, Joback 152.5300 °C, Gold/Ogle 97.9669 °C, 평균 125.2485 °C, 선택 BP 362.4402 °C, 25 °C 증기압 2.8772e-7 mmHg. 서비스 상태가 degraded임을 함께 기록했다. 예측값에서 중성 분자가 25 °C에서 고체일 가능성을 추론했으며, 측정치나 염/다형체 분석으로 주장하지 않는다.
- 기존 MOPAC 최적화 출력에서 44원자 좌표를 추출하여 SDF와 3D PNG를 만들었다. 기존 계산 재사용이며 새 MOPAC 실행이나 Discovery Studio 결과가 아니다.
- Discovery Studio Visualizer 설치·분석은 공식 다운로드 등록 양식이 필요하여 진행하지 않았다. 등록/개인정보 입력은 하지 않았다.
- Pi 0.73.1, Feynman 0.5.85를 프로젝트 무시 경로에 설치하고 OpenCode 1.19.6과 함께 Skill 검색을 확인했다. 인증 provider가 없어 어느 하네스에서도 LLM 기반 Skill 추론은 실행하지 않았다.
- Aspirin에 `prepare_target.py` 일반 입력 준비 후 기존 AiZynthFinder CPU assets로 별도 실제 smoke inference를 수행했다. 2개 경로가 반환되고 top route는 1단계/2 precursor이며 stock flags는 2개다. reaction class는 `Unrecognized`; score는 수율/확률이 아니고 route chemistry를 독립 검증하지 않아 조건 모델에는 넘기지 않았다. raw/status/log는 `results/_workflow_smoke_aspirin/`, `logs/aspirin_generalization_aizynthfinder_2026-12-16.log`에 있다.
- Paracetamol 입력도 별도 테스트했다. RDKit 파싱, C8H9NO2 구조, 6개 모델 manifest 생성만 성공했고 모델 상태는 모두 `not_run`이다. 여러 물질을 위한 입력 생성은 작동하지만 전체 일반화 pipeline 성공은 아니다.
- EPI Suite web beta로 주요 반응물·glycidyl ether 중간체·용매 등 7종을 추가 요청했다. 7개 모두 HTTP 200이고 원본 SHA/schema 검증도 통과했으나 API experimentalValues는 모두 비어 있다. 물, isopropylamine, alcohol의 일부 추정은 NIST 값과 큰 차이를 보여 결과를 screening-only로 제한했다. 상세 대조·공정 문맥은 `results/epi_suite_route_materials/analysis.md`에 있다.
- Skill을 감사·보완했다. `run_yieldbert.py`가 대상물질 수율 runner가 아니라 Buchwald–Hartwig held-out benchmark 전용임을 명시했다. `prepare_target.py`의 SynthEx clone path 오타를 고쳤다.
- 교수님 예시 추출본 31개 파일을 다시 읽고 SHA inventory를 남겼다. 원본 `reference/ai_synthesis_final_project_example.zip`은 현재 작업 폴더에 없다. 예시 Propranolol 결과는 재사용하지 않았다.
- OpenCode/Pi/Feynman 설치 및 no-auth 상태를 다시 점검했고, registration/auth가 필요한 절차를 기록했다. OAuth/API login은 하지 않았다. DOCX/PDF 렌더와 Solar Pro 4 최종 생성은 여전히 하지 않았다.
- 새 고정 Python 환경에서 `pip check`, Metoprolol evidence rebuild(7개 검증), MOPAC geometry export가 통과했다.
- Markdown 지원 자료의 DOCX 변환은 1개 표와 2개 그림을 포함하며 열기 검사를 통과했다. 보고서 검증기는 1쪽 fixture를 통과시키고 21쪽 fixture를 20쪽 제한으로 거부했다. 최종 PDF renderer를 찾지 못했고 최종 보고서/PDF는 만들지 않았다.

## 모델별 Metoprolol 상태

| 모델 | 상태 | 한계 |
|---|---|---|
| AiZynthFinder | 실제 CPU 경로 예측 성공 | 반응 클래스 미인식; 재고 플래그는 가정; 점수는 수율 아님 |
| SynthEx | 미실행 | offline demo는 모의 실행; 실제 서비스는 credential/API 필요 |
| ASKCOS | 실제 CPU 추론 성공, 2개 반응 | 일부 원시 단위 미확인; ranking score는 수율 아님 |
| Parrot | 실제 CPU 추론 성공, 2개 반응 | ranking score는 수율 아님 |
| Yield-BERT | Metoprolol 예측 미실행/적용 불가 | 확보 checkpoint는 Buchwald–Hartwig HTE 범위 |
| DRFP | Metoprolol 수율 예측 미실행/적용 불가 | AZ benchmark와 지문 표현만으로 대상 반응 수율 산출 불가 |

버전/커밋과 증거 경로는 `results/metoprolol/model_versions.json`, `results/metoprolol/normalized/evidence_index.json`에 기록했다.

## GitHub push 및 보안 검사

- `origin/main...HEAD` 변경 집합 166개 파일, 총 1,377,740 bytes, 최대 236,495 bytes를 확인했다. 금지 경로/대용량 asset 패턴 일치 0, 키/토큰/개인키 패턴 0, 개인 경로/사용자명 패턴 0.
- `.gitignore`에서 `models/`, `reference/`, `.venv/`, 자격 증명 경로 제외 동작을 기존에 확인했다. 외부 클론, 가중치, 학습 데이터가 제출 변경 집합에 포함되지 않았다.
- `git push --dry-run origin main` 및 실제 push가 두 차례 성공했다. 첫 push 후 기록 갱신 커밋 `981807d5d3faa847cc28c28cebe32f5a9884adf5`도 push되었으며, 원격 `main` SHA와 로컬 HEAD가 일치함을 확인했다. 이후 현황 문서의 최종 완료 상태 갱신은 커밋 후 동기화한다.
- `git diff --check`는 기존 원시 로그/MOPAC 출력을 포함해 공백/EOF 지적을 반환했다. 증거 파일을 변형하지 않으며 이번 변경분에서는 검사 예외/원인 기록으로 남겼다.

## 미완료 및 다음 작업

1. 이번 보완 결과, EPI raw responses 및 로컬 감사 문서를 security scan 후 의미 있는 local commit으로 저장한다. 이번 지시에는 push 요청이 없으므로 원격은 이전에 검증한 SHA에 머문다.
2. Metoprolol 실제 3개 모델 결과는 확보했지만 6개 모델의 fresh clean clone end-to-end inference는 미통과/미검증이다. Yield-BERT 대상 예측 runner가 없고 SynthEx는 인증 API 경로다.
3. 최종 한국어 DOCX/PDF 생성은 Solar Pro 4가 Skill을 읽어야 한다. workspace에 Solar callable integration이 없고 현재 호출 금지 상태이므로 보류한다.
4. 실제 PDF renderer와 PDF가 없으므로 최종 페이지 수 검증은 미실행이다.
5. Discovery Studio는 사용자가 공식 등록/다운로드/설치를 해야 한다. 설치 후 prepared SDF 시각화 가이드가 readiness audit에 있다.
6. Pi/Feynman/OpenCode에서 실제 Skill LLM 추론은 사용자 provider 계정 인증 후 가능하며 현재 미실행이다.

세부 실행 명령, 오류, 해결 과정은 `logs/final_completion_prep_2026-12-16.md`, `logs/professor_reference_audit_2026-12-16.json`, `report/final_skill_readiness_audit_2026-12-16.md`에 기록했다.


## 2026-12-16 ?? ?? ? ?? ??

- EPI Suite Web beta? Metoprolol route? ? ???/???/?? 7?? ?? ????. raw JSON, response headers, request metadata, SHA-256, `comparison.csv`, `analysis.md`? `results/epi_suite_route_materials/`? ????. `validate_epi_batch.py --input ... --output-dir ...` ??? 7/7 ????. ? ?? ?? ?? ?? ??? usage ??? ???, ??? ?? ?????. ??? identity/hash/schema? ??? ??? ???? ???? ???. EPI ???? ??/??? ?? ?????, ?? ???? ?? ???? ?? ???? ???.
- Aspirin? ?? AiZynthFinder ???? ?? CPU route smoke? ????. ?? ? ??? ?? inference? ????. ?? ???? `Unrecognized`? ?? ?? inference? ?? ???. Paracetamol? ??/??/manifest ??? ???? 6? ??? ?? `not_run`??. ?? ???? ?? ???? ?? 6-model pipeline? ?? ???? ???.
- OpenCode 1.19.6 Skill discovery, Pi 0.73.1 ???? command discovery, Feynman 0.5.85 doctor? ????. ? ?? ?? ??? provider? ?? ?? Skill? ?? LLM ?? ?? ??? ?????. ?? ??? readiness audit? placeholder? ?? ????.
- Discovery Studio ?? ???? ??, ??? ???? ?? ?? ?, ?? 44-atom MOPAC SDF? ?? ??? ??? ?? ??? readiness audit? ????. ??/??/??? ?? ???.
- ?? ZIP ??? ?? ????? `reference/`? ??, ??? 31? ??? ?? ???? ?????. Propranolol ?? ??? ?? ??? ???? ???.
- ?? Solar Pro 4 ??? prompt? evidence checklist? ????. callable Solar ??, Solar ??, ?? DOCX/PDF, PDF ??? ? ?? 20? ?? ??? ?? ??. ??? ?? ???? ????? ??? ?? ??? ??? ?? ??? ???. Solar Pro 4? ???? ???.
- ?? ?? ??? ????/?? clone/??? ??? ?? ?? ? `git diff --check` ? ?? ????. ?? GitHub push ??? ???? ?? ???? push?? ???.

- ??? ?? ?? `693b7f0` ?? ??. ?? push? ?? ???, ?? push ??? `origin/main`? ??? ???? ?? ?? `main`? 1 commit ?? ??.
- staged diff ?? ???? ??? AiZynthFinder ?? stdout ??? ? `precursors not in stock:` ? ? ?? ??? ????. ?? ?? ?? ???? ???? ?? ??? ????. ???? ??/???? ?? ???? ?? ??? ???.
