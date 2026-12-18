# PROGRESS.md

Updated: 2026-12-16 (Asia/Seoul)

## 현재 상태

최종 분석 대상은 사용자가 확정한 Metoprolol free base(입력 구조에 입체화학 지정 없음)이다. **현재 지시:** 사용자의 정확한 최소 프롬프트는 현재 OpenCode Solar Pro 4 max 세션에 최종 보고서 작성과 같은 세션의 로컬 검증을 승인한다. Solar가 직접 작성·저장·변환·검증하고, 검증 실패 시 근거를 사용해 자신의 초안만 최대 2회 보정해야 하며 추가 승인이나 별도 세션을 요청하지 않는다. 이 문서의 이후 “사용자가 재생성/별도 승인 대기” 상태 문구는 해당 시점의 역사 기록으로만 읽고 현재 지시를 따른다. Codex는 Solar API를 호출하거나 보고서 본문을 작성하지 않는다.

## 최종 보고서 생성 및 사후 감사 (2026-12-16)

- 사용자가 OpenCode 1.19.6에서 `upstage/solar-pro4`, reasoning `max`로 `skill/ 폴더의 지침에 따라 최종 보고서를 작성해 줘.`를 입력했다. 세 파일 생성 성공. Session `ses_d8249db71ffeLccnC5jP3sncez`; input 206,842, output 14,927, reasoning 6,799, cache-read 3,998,400 tokens; 표시 비용 $0.3280278; 315.948초. Provider request count/청구액은 미확인.
- 파일 무결성: MD 35,946 bytes / SHA-256 `182d4e7d708fb377bf8bbb8add47a82cc6ecddad5760257bb8792350776f3636`; DOCX 236,404 bytes / `7b8d99cad14af03399ac8ec2b65c94ab8e737eaf40c7d93f8aa53a79bd063450`; PDF 745,819 bytes / `e4040e852f1436d7cb47aaf1514a754e2e85e9bc5970052afbb3c5d3fb23073e`.
- `validate_report_package.py` 통과: PDF 12쪽, images=4, tables=21, paragraphs=178. 페이지 제한/문서 구조 검증이며 과학적 정확성 검증은 아니다.
- `check_numbers.py`는 235 occurrence 중 183개를 근거 검색 실패로 표시(exit 1). 원천 자료를 의미/단위/분자/단계 기준으로 대조했고 수치 불일치는 확인하지 못했지만, checker의 실패를 성공 처리하거나 우회하지 않았다. 22개는 장/절/표 번호, 8개는 명령/절차/제한값이었다. 상세 분류와 source scope 및 정규식 한계는 `logs/final_report_quality_audit_2026-12-16.md` 참조.
- 중대 내용 갭: AiZynth route의 `O=C(OO)c1cccc(Cl)c1`을 “chloroacetic acid peroxide”로 잘못 명명; OpenCode inference 미실행 및 PDF 미렌더라는 stale 문장; 여섯 공식 모델 저장소 URL 누락. 현재 보고서는 제출하지 말 것. Skill에 구조-이름 검증, 직접 공식 URL/출처, 현재 산출물 상태 확인 지침을 추가했다. Solar 재생성은 사용자가 수정 Skill을 확인한 뒤 직접 수행해야 한다.
- `logs/HACL_AI_verification_evidence.md`와 `logs/HACL_AI_verification_draft.md`에 성공 생성, 토큰/비용/시간, validator 및 내용 audit를 추가했다. 사용자 이름/학번, 숙련도 체크, 최종 확인/서명은 사용자 입력 대상이다.
- 최종 감사 및 파일 목록: `logs/final_report_quality_audit_2026-12-16.md`, `report/submission_file_index_2026-12-16.md`. 보안 검사 후 커밋 `25da7fc98f173d4c25e43634b8b616ef484d11d4`를 origin/main에 push했으며 원격/로컬 SHA가 일치했고 working tree는 clean이었다.

## 완료 및 검증한 작업

- 기존 AiZynthFinder, ASKCOS, Parrot, MOPAC 결과를 재사용했다. AiZynthFinder 4.4.1은 4개 경로를 반환했고 최상위 경로는 3단계, 말단 4개가 재고 표시를 받았으나 모든 반응 클래스는 `Unrecognized`였다. 재고 표시는 가용성 보증이 아니며 route score는 수율이 아니다.
- ASKCOS CPU 실제 추론은 두 반응에서 각각 조건 10개를 반환했다. Parrot CPU 실제 추론은 두 반응에서 각각 15개 순위 결과를 반환했다. 조건 순위 점수는 수율로 취급하지 않는다.
- US6252113B1 작업 예를 재검증했다. 1단계는 NaOH를 약 3시간에 걸쳐 넣고 약 50–60 °C로 가열, 1시간 더 교반 후 진공 증류하며 중간체 수율 약 80%(이론량), GC 순도 98%다. 2단계는 epoxide/isopropanol/isopropylamine 3–6 당량, 환류 2–5시간, Metoprolol base 약 95%(이론량), 순도 96%다. 이는 특허의 실험 보고값이다.
- EPI Suite web beta MPBPWIN v1.44로 중성 Metoprolol 실제 추정 요청 성공(HTTP 200). 선택 MP 116.1546 °C, Joback 152.5300 °C, Gold/Ogle 97.9669 °C, 평균 125.2485 °C, 선택 BP 362.4402 °C, 25 °C 증기압 2.8772e-7 mmHg. 서비스 상태가 degraded임을 함께 기록했다. 예측값에서 중성 분자가 25 °C에서 고체일 가능성을 추론했으며, 측정치나 염/다형체 분석으로 주장하지 않는다.
- 기존 MOPAC 최적화 출력에서 44원자 좌표를 추출하여 SDF와 3D PNG를 만들었다. 기존 계산 재사용이며 새 MOPAC 실행이나 Discovery Studio 결과가 아니다.
- Discovery Studio Visualizer 설치·분석은 공식 다운로드 등록 양식이 필요하여 진행하지 않았다. 등록/개인정보 입력은 하지 않았다.
- Pi 0.73.1, Feynman 0.5.85를 프로젝트 무시 경로에 설치하고 OpenCode 1.19.6과 함께 Skill 검색을 확인했다. 인증 provider가 없어 어느 하네스에서도 LLM 기반 Skill 추론은 실행하지 않았다.
- Aspirin에 `prepare_target.py` 입력 정규화 후 AiZynthFinder 4.4.1 CPU 실제 smoke inference를 수행했다. 2개 경로가 반환되고 top route는 solved 1단계/2 precursor, stock flags 2개이며 search score 0.9976이다. Template class는 `Unrecognized`여서 route chemistry는 별도 검토되지 않았고 조건 모델에는 전달하지 않았다. raw output/status/log는 `results/_workflow_smoke_aspirin/`, `logs/aspirin_generalization_aizynthfinder_2026-12-16.log`에 있다. 이 결과는 Metoprolol 결과가 아니다. Paracetamol은 구조 입력/manifest 준비만 성공했고 모델은 모두 `not_run`이다.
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

1. 현황 문서의 마지막 완료 표시를 커밋하고 민감정보 검사 후 원격 동기화한다.
2. Historical checkpoint: 종전 호출 제한에 따른 대기 상태였으며, 현재는 사용자의 최소 프롬프트가 활성 Solar Pro 4 max 세션의 작성·검증을 승인한다.
3. PDF 페이지 수 검증은 실제 renderer를 사용할 수 있을 때 최종 산출물에 수행한다.
4. Discovery Studio는 사용자가 공식 등록 절차를 직접 진행하지 않는 한 설치·분석을 보류한다.
5. Pi/Feynman/OpenCode에서 실제 Skill 추론을 검증하려면 승인된 provider 인증이 필요하다. 로그인이나 키 수집은 하지 않는다.

세부 실행 명령, 오류, 해결 과정 및 출처는 `logs/continuation_2026-12-16b.md`와 추가 분석 문서에 기록했다.

## Supplemental preflight record (reconstructed from logs and result files)

- The appended status block introduced after commit 8f4fe12 was corrupted into literal question marks. The prior intact contents were restored from that commit; this block only records facts verified in execution logs and result artifacts.
- EPI Suite Web beta returned HTTP 200 for seven route materials/solvents. Response SHA/schema validation passed 7/7; the API experimentalValues fields were empty. Estimates are screening outputs, and scientific accuracy is not implied.
- Aspirin has one actual AiZynthFinder CPU smoke result. Its reaction class is Unrecognized, and no follow-on condition inference was run. Paracetamol has input/structure preparation only; its model statuses remain not_run.
- The extracted professor example contains 31 files. The original ZIP is absent under the project reference folder; its external location is unverified. Example outputs remain reference-only.
- OpenCode 1.19.6 discovers the synthesis-report Skill. Upstage Solar Pro 4 and Solar Mini 4.5 appear in the local model catalog and the provider credential list, but no Solar API request was made. Credential values and account balance were not inspected.
- Microsoft Word is installed (Office Click-to-Run 16.0.20625.20206). A test DOCX opens through COM, but PDF export did not complete within 40 seconds. The test-created Word processes were stopped. No PDF was generated.
- Current local main contains commits 693b7f0 and 1c1ff5d beyond origin/main. No push has yet occurred for these commits.

## Final preflight (2026-12-16)

- UTF-8/text audit passed for 254 project text files with no invalid decode, replacement characters, or suspicious question-mark runs; a BOM-marked UTF-16 raw log was decoded without changing it. Target evidence manifest confirmed 44 paths and Metoprolol identity. Full audit: `logs/utf8_audit_2026-12-16.json`; evidence preflight: `logs/report_input_audit_2026-12-16.json`.
- Upstage Solar Pro 4 and Solar Mini 4.5 high/max comparison is designed in `report/solar_reasoning_comparison_plan.md`; no API call was made. Await user approval after the estimated four-call usage/cost and uncapped-output risk are reviewed.
- Word opened the DOCX fixture and counted one page, but both automated PDF export methods timed out. No final report or PDF exists; 20-page validation remains unrun. See `logs/final_preflight_2026-12-16.md`.

## Solar Mini 4.5 high first test (2026-12-16)

- One approved small JSON validation request completed with one model step; no tools, retries, final report, or other reasoning tests ran. Reported usage: 33,253 input / 1,178 output / 6,951 reasoning tokens; cost $0.0065769; 28.93 seconds; manual score 10/10. Raw event, parsed JSON, hashes, attempt record and validation are in `logs/solar_reasoning_comparison_2026-12-16/`.
- An initial local argument parse error made zero API requests and was fixed by placing the prompt before CLI options. Remaining three cells await individual approval.
- Edge 159 headless PDF generation from a fixture passed the existing PDF package validator at 1 page; the PDF contained one structure image and extracted all tested chemical symbols. Word export timeout root cause remains unknown. No final report or PDF exists.

## Solar Pro 4 high and PDF stress verification (2026-12-16)

- One user-approved Solar Pro 4 high comparison call completed: 33,271 input, 531 output, 4,348 reasoning, 38,150 total tokens; OpenCode-reported cost $0.0158361; 52.74 seconds. OpenCode 1.19.6 catalog context/output limits were 524,288/131,072. `high` was explicitly selected; OpenCode does not expose a separate per-request context cap in this event stream and no per-call output cap was set. One model step was observed; no tool/retry event, authentication error, quota error, or automatic retry occurred. Provider transport retry telemetry is unavailable. Inputs and prompt matched the Mini high test. Raw/parsed output, metadata, hashes, and manual validation are in `logs/solar_reasoning_comparison_2026-12-16/`.
- Fixed manual rubric: Mini high 10/10; Pro high 9/10. Pro omitted the distinction between SynthEx's simulated offline demo and live inference. Its other required claims and cited paths passed. No model judge was used. Neither max variant ran; each requires separate approval. Do not infer a final-report setting from these small tests; the professor's max baseline remains untested. The final report remains ungenerated.
- Edge headless generated a five-page fixture with four tables, five PDF image instances, explicit page breaks, four page markers, and preserved degree, plus/minus, beta, arrow, subscript, minus, and micro code points. The package validator passed at 5/20 pages. A separate visual/table fixture rendered to 21 pages and was rejected with `PDF exceeds page limit: 21>20`. Reproducible fixture Markdown is under `logs/pdf_fixtures/`; summary is `logs/pdf_fixture_validation_2026-12-16.json`. Word export timeout cause remains unknown.
- Edge wrote stable PDFs and returned success despite a non-fatal `plugin_browser_pipe` collision warning. No final PDF was created. Detailed record: `logs/solar_reasoning_test_2026-12-16.md`.

## Solar Pro 4 max comparison (2026-12-16)

- One approved Pro 4 max call completed with the same frozen Skill, prompt and evidence packet as Mini high and Pro high; all 11 attachment hashes and prompt hash matched. Model `upstage/solar-pro4`, OpenCode 1.19.6, explicit `max`; catalog context/output 524,288/131,072, with no exposed per-request context cap and no per-call output cap. One model step/request observed, no tool/retry/auth/quota event; transport retry telemetry unavailable.
- Usage: 33,276 input / 871 output / 1,055 reasoning / 35,202 total; reported cost $0.012294; 31.87 seconds. Manual fixed rubric: 9/10. It still omitted the required distinction that the offline SynthEx demo is simulated and not live target inference. No extra hint, retry or judge call was used.
- Across three calls (Mini high, Pro high, Pro max): 99,800 input / 2,580 output / 12,354 reasoning / 114,734 total tokens; reported cumulative cost $0.034707; cumulative elapsed time 113.54 seconds; 3 observed model steps. Mini max remains unrun pending separate approval. The final report remains ungenerated. Post-max preflight passed: 44 required evidence files present; UTF-8 audit passed for 281 files; changed-file security scan found no credential patterns or files above 5 MB.
- The raw Pro max JSONL was initially written by PowerShell as UTF-16LE; it was normalized to UTF-8 preserving event content. A local condition-rubric assertion initially produced a false negative due to literal hyphen/en-dash and `reflux`/`refluxes` wording; the source-aware check corrected the score to 9/10 without changing or rerunning model output. Details are in `logs/solar_reasoning_test_2026-12-16.md`.


## Four-cell Solar reasoning comparison complete (2026-12-16)

- Mini 4.5 max: one successful call, 33325 input / 1242 output / 9955 reasoning / 44522 total tokens; $0.0078113 reported; 55.50 s; one observed step; manual rubric 10/10. Frozen input hashes matched all earlier tests.
- Across all four: 133125 input / 3822 output / 22309 reasoning / 159256 total; $0.0425183 reported; 169.04 s; 4 observed steps. Pro 4 high and max each missed only the explicit simulated SynthEx offline-demo distinction; Mini high and max scored 10/10.
- Historical comparison checkpoint; the report was generated later. The current active-session generation/validation rule is recorded at the top of this file and in SKILL.md.
- Local Skill checklist passed 13/13. Edge fixture procedure remains documented. The final report generation and GitHub push were requested; prepare security checks before pushing.


### Final audits after graph generation

- `audit_skill_requirements.py`: 13/13 passed; the configured report model and variant match the invocation template.
- Report-input manifest: Metoprolol identity and 44/44 evidence paths passed; final report outputs remain absent.
- UTF-8 audit: 293 files passed. PDF fixtures remain 5 pages (valid) and 21 pages (correctly rejected).


## GitHub push after four-cell comparison (2026-12-16)

- Pre-push audit covered the cumulative 46-file outgoing diff from `origin/main`: no credentials, no file above 5 MB, no `models/`, `reference/`, or `.venv/` paths; `git diff --check` passed. Origin was `https://github.com/minamo3201/AI_Synthesis_Final_Project.git`; dry-run succeeded.
- Push advanced `main` from `3b30d1efcd00809de57972c0e9c96d4c88dacebf` to `2747a355dbd6fca86994092e2f7e191578f372b6`. `git ls-remote` matched local HEAD at that time. Later local work is handled separately; this review does not push it.
- No final report was created and no data-mining files were accessed or changed.

## Final submission readiness review (2026-12-16)

- Rechecked the professor rubric and extracted example. The example ZIP original is still absent from `reference/`; its extracted copy is retained. We have not represented its Propranolol outputs as project runs.
- `validate_report_inputs.py`: 44 linked/required files checked, zero missing and zero errors; expected final Markdown/DOCX/PDF are all absent. `audit_skill_requirements.py`: 13/13 pass. This is file/requirements preflight, not a proof of Solar access or full model reproducibility.
- Discovery Studio readiness: existing MOPAC geometry SDF is 4,122 bytes, 44 atoms/44 bonds, neutral, SHA-256 recorded in the readiness report. Official Visualizer download requires a user-submitted registration. No install/account action was performed; actual SDF import and substrate-accessibility calculation remain unverified.
- EPI route-material analysis already covers seven starting/reagent/intermediate/solvent entries plus Metoprolol; all values are estimates and the responses contain no experimental values. Several outliers and measured-reference caveats are documented; no extra endpoint requests were made.
- OpenCode project Skill discovery and Pi RPC Skill enumeration were previously verified; Feynman diagnostics do not prove Skill execution. No cross-harness model call succeeded because provider authentication is absent.
- Added `report/final_submission_readiness_2026-12-16.md` and `logs/final_submission_readiness_2026-12-16.md`. The one-line Solar prompt is not proof that an external interface can access local files; the actual Solar UI must receive the Skill/evidence. No Solar calls, final report, install, registration, or push occurred in this review.
- Historical checkpoint: Discovery Studio was later completed. The remaining report action is performed by the already-authorized active OpenCode Solar Pro 4 max session; it does not require another approval.

## Discovery Studio output and reactive-site audit (2026-12-16)

- User confirmed BIOVIA Discovery Studio Visualizer registration/install and reports opening the existing MOPAC PM7 Metoprolol SDF, displaying Ball and stick and CPK, and saving two images.
- Installed-app registry confirms BIOVIA Discovery Studio 2025 Client 25.1.0. Actual files were named `metoprolol_DS_ball_stick.png.png` and `metoprolol_DS_CPK.png.png`; both are valid PNGs, respectively 1413×606 and 1408×622. Originals preserved; standard `.png` copies and separate whitespace-trimmed report images created and verified.
- DS `Structure > Solvent Accessibility` metadata states protein-residue scope. We do not claim it computes small-molecule reaction-site accessibility. Qualitative site/steric notes are in `results/metoprolol/discovery_studio_visualizer_analysis.md`.
- Added reproducible RDKit/FreeSASA static site-SASA proxy using four already-computed MOPAC PM7 geometries (phenolic O, epichlorohydrin chloromethyl C, glycidyl epoxide C, isopropylamine N). No MOPAC rerun. Numeric proxy is not DS output, molecular approach probability, barrier, rate, selectivity, or yield.
- Updated Skill, evidence index and report manifest. Evidence preflight expanded to 59 paths with zero missing/errors; Skill audit remains 13/13; Solar API calls 0. Final report/docx/pdf remain absent.
- An initial crop helper had an invalid Pillow API (`ImageChops.grayscale`) and stopped; corrected to `ImageOps.grayscale`. CPK had a one-pixel white capture border that defeated foreground detection; excluded it before cropping. Both original captures remain untouched.
- Pre-push scan: 22 files, 468,176 bytes total, largest 73,958 bytes; blocked external/environment paths, credential/private-key/token patterns, personal profile paths, and >5 MB files all absent. `git diff --cached --check` passed.
- Local commit `79ca548` (`Add Discovery Studio visual analysis evidence`) was created. `git push --dry-run origin main` and actual push succeeded. `git ls-remote origin refs/heads/main` matched local HEAD at `79ca54862b0d9243b2b36fa277f40bedaae54874`; working tree was clean after push. This push contains only the AI Synthesis project.


## Harness and clean-checkout follow-up (2026-12-16)

- OpenCode 1.19.6 has an Upstage auth entry without exposing its value. Pi 0.73.1 has no configured Solar model/key; Feynman 0.5.85 has no authenticated model and explicitly blocks Pro-class IDs. No Solar call was made.
- Added a credential-free Pi custom-provider template and a harness/reproduction plan. Pi inference needs a separately approved user credential and one approved smoke request; Feynman cannot provide Solar Pro 4 parity under current policy.
- First clone passed the 59-file preflight/Skill audit but MOPAC hash check exposed CRLF conversion. After .gitattributes fix, second clean clone at 7f5296c passed 61-file preflight and Skill 13/13; RDKit/FreeSASA outputs reproduced byte-for-byte (both output hashes matched). This does not prove six-model inference reproduction.
- Terminal rendering looked corrupted, but UTF-8 scans found no U+FFFD in Skill, progress, plan, or audit files.
- Historical checkpoint before the user report attempt: report generation and page-count validation were pending. The later current instruction authorizes the active Solar session to finish them without another approval.

## Final report pipeline failure and HACL preparation (2026-12-16)

- Inspected sanitized OpenCode sessions. The confirmed Pro 4 max attempt passed manifest validation, then invoked check_numbers.py without required --report/--dir options; OpenCode tool exit was 1. Session metadata confirms no files changed. Final Markdown/DOCX/PDF are absent.
- Added argument/path guards to check_numbers.py and ordered finalize_report.py. It blocks missing/empty Markdown before any checker/converter, passes mandatory flags, converts DOCX, renders Edge PDF from the same Markdown, and verifies the real PDF page count and visuals.
- Synthetic fixture verification passed three cases, including full DOCX/PDF path and one-page PDF. Initial fixture run exposed Windows console encoding failure; UTF-8 child output and safe log escaping fixed it. No submission report was created.
- Added HACL evidence and formal draft; personal details, checkboxes, individual reflections/signature remain for the user. The HWPX template was not found in the project or extracted example folder.
- Added submission file index and updated README, AGENTS, Skill, and manifest. Existing files and model results were not moved or deleted.
- Latest static checks: manifest 65/65 files present (0 missing, 0 errors); Skill audit 13/13; finalization fixtures 3/3 pass (including missing-report fail-fast and synthetic one-page DOCX/PDF package); UTF-8 scan found no replacement characters in 11 key files. Solar API calls: 0; final Markdown/DOCX/PDF remain absent.


## Final report pre-regeneration remediation (2026-12-16 latest)

- [x] Preserved the exact prior Solar-authored MD/DOCX/PDF in report/archive/preaudit_2026-12-16/ and verified their SHA-256 digests against the originals.
- [x] Updated SKILL.md, chemical identity registry, reaction-stage crosswalk, content audit, evidence-aware numeric audit, and ordered finalizer; no Solar API/model call and no report prose edit.
- [x] Python syntax checks passed. Fixture pipeline passed 6 checks including semantic numeric mismatches, DOCX/Edge PDF, package validation and unchanged submission-Markdown hash.
- [x] Report input preflight checked 72 paths with 0 missing / 0 errors.
- [x] Existing report intentionally fails the new content and number audits; it is retained as the pre-audit version, not submitted.
- [x] Updated quality audit and HACL evidence/draft; see logs/pre_regeneration_remediation_2026-12-16.md.
- [ ] Active OpenCode Solar Pro 4 max session writes the report from the existing minimal prompt, runs the integrated finalizer, and confirms the actual PDF is <=20 pages; no new prompt/approval/session is required by the project instructions.
- [ ] User fills HACL personal details, self-assessment, reflection and signature. GitHub push will follow the authorized clean security review.


### GitHub synchronization (2026-12-16)

- Local commit 4bc1ebe8481b7189ec4af6715a4ac9cbfd18b492 was pushed to origin/main; ls-remote SHA matched and the worktree was clean. At that checkpoint the report remained the pre-audit version; the active-session generation instruction is now explicit.


## Active OpenCode Solar report-session instruction (2026-12-16 latest)

- User reported that the active OpenCode Solar Pro 4 max session received the exact minimum prompt but asked for a rerun/additional approval instead of authoring the report. A session transcript, ID, token/cost telemetry for this failed attempt were not available for independent verification.
- Cause: older AGENTS/Skill/README/audit notes gated final report generation on another user approval and directed the user to run a separate session; Skill also said to stop after validation errors. These conflicted with the current request to complete report generation.
- Corrected instructions: the exact minimum prompt itself authorizes the active Solar report-author session to write/save Korean Markdown, run DOCX/Edge-PDF conversion and verify actual pages. Solar may fix its own prose from cited evidence and revalidate at most twice; it must never alter source evidence, invent values, suppress errors, or ask for another approval/separate Solar request. Codex remains prohibited from Solar API calls and report-prose authoring.
- OpenCode project config continues to register ./skill and does not impose a model default; the active session already has Solar Pro 4 max selected. Other APIs, Pi/Feynman tests, and comparisons remain outside this report authorization.
- HACL evidence/draft updated. This policy correction does not claim the new report has been written or passed validation. The report must pass its existing content/numeric audits and actual PDF <=20 pages before submission.

## 수치 검증·변환 재현성 보완 (2026-12-17)

- [x] 기준 제출 커밋 `59cabe0faa932242ceda647ea5ae993bf8af7fc7` 및 기존 MD/DOCX/PDF 해시 보존 확인. 보고서 본문과 제출 PDF/DOCX는 수정하지 않음.
- [x] checker의 문맥/표/JSON 필드/단위/식별자 처리를 보완하고 잘못된 값·단위·물질·단계 회귀 fixture를 추가. fixture pipeline, Skill 감사(13/13), 입력 manifest(75개, missing/errors 0) 통과.
- [x] canonical Markdown을 직접 읽는 DOCX/Edge PDF 변환 fixture 통과; 표 인용, 이미지, 코드 줄바꿈, 화학 기호 확인. 21쪽 fixture는 20쪽 제한에서 차단됨.
- [x] ASKCOS/Parrot WSL 안내를 실제 runner 옵션/로그와 맞춰 갱신. 이번에는 문법/help만 확인했으며 신규 추론은 하지 않음.
- [ ] 현 보고서 수치 검사는 263개 중 258 verified, 5 failed. 남은 항목은 실행 횟수/정책 숫자의 인용 alias 또는 인용 누락이며 보고서 본문을 고치지 않았으므로 미통과를 유지함.
- [ ] Solar Pro 4 max 최소 프롬프트 재생성 후 같은 세션에서 finalizer가 numeric/content audit, 변환 및 실제 페이지 수를 통과해야 함.
- 세부 기록: `logs/numeric_checker_reproducibility_fix_2026-12-17.md`. Solar/API 호출 및 모델 실행 없음.

## 최신 Solar 보고서 한도 중단 후 상태 (2026-12-16)

- 사용자가 Solar Pro 4 max 재생성 중 API request limit로 중단했다고 보고하였습니다. 별도 세션/사용량 telemetry는 확인되지 않았으며 Codex는 추가 호출하지 않았습니다.
- 최신 `report/metoprolol_final.md`(48,684 bytes; SHA-256 `2c83555937c09af973fcb4306ce384df19628f7a28fc0695a5273b17c3bdb4cb`)를 `report/archive/api_limit_2026-12-16/`에 동일 해시로 백업하였습니다. 기존 DOCX/PDF는 preaudit 파일과 같아 이전 버전이었습니다.
- 최신 원고의 static content audit은 통과하였습니다. 핵심 정체성/경로/URL/SynthEx 구분을 확인하였습니다.
- 기존 DOCX 변환은 표의 6번째 파싱 열로 실패했습니다. 원본 원고·스크립트 수정 없이 임시 변환본에서 표 셀을 합쳐 DOCX와 Edge PDF를 재생성하였습니다. 패키지 검사 통과: PDF 10쪽, 이미지 4, 표 22, 문단 191. 페이지 시각 검토에서 두드러진 잘림/빈 페이지는 발견하지 않았습니다.
- 최신 수치 checker는 exit 1: 303건 중 197 verified, 106 failed, manifest errors 0. 실패에 자동 추출/인용형식 오탐이 있으나 전체를 오류 없음으로 확정하지 않았습니다. 따라서 형식상 PDF는 준비됐으나 자동 수치 검증은 미통과이며 완전한 QA 통과로 보고하지 않습니다.
- Solar 제한 event, 변환 실패/우회 절차, 결과 해시와 시각 점검은 `logs/HACL_AI_verification_evidence.md`, `logs/HACL_AI_verification_draft.md`, `logs/final_report_api_limit_review_2026-12-16.md`에 기록하였습니다.
## Solar 보고서 생성 후 검증 중단 (2026-12-18)

- [x] 최신 Solar Markdown(49,724 bytes)을 해시와 함께 보존하고, 기존 12월 16일 DOCX/PDF도 archive에 보존함.
- [x] 최신 Markdown content audit 통과(오류 0), 수치 checker 실행: 269개 중 267 verified, 2 citation failures, manifest missing source 1건.
- [x] 통합 finalizer 실제 실행. 수치 감사 실패로 exit 1; DOCX/PDF 변환 단계에 도달하지 않았으며 기존 출력은 덮어쓰지 않음.
- [x] 기존 DOCX/PDF package validator 통과: 기존 PDF 10쪽, 이미지 4개, 표 22개, 문단 191개. 최신 Markdown 산출물이 아님.
- [ ] 최신 Markdown은 ASKCOS/Parrot 지침에 `<user>`, `<parrot-env>`, `<reviewed-reaction.txt>` placeholder가 있고 AiZynthFinder/finalizer PowerShell 블록의 `^` 줄 연결도 유효하지 않음. 최신 PDF/DOCX가 없어 완성 제출물로 부적합.
- [ ] finalizer 통과 최신 DOCX/PDF 없음. 기존 10쪽 패키지는 형식상 fallback이나 이전 감사의 인용·재현성 문제가 남아 완전 제출 적합으로 보증하지 않음.
- 오늘 Solar session/token/cost telemetry는 확인 불가. Solar API 호출 및 본문 수정 없음.
- 상세 기록: `logs/report_validation_interrupted_2026-12-18.md`; 현재 감사 JSON 두 파일은 `logs/*_2026-12-18_post_solar.json`.
