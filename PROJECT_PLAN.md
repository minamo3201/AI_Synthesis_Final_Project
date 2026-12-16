# 프로젝트 수행 계획

## 목표

Metoprolol을 대상으로 재현 가능한 합성 경로·반응 조건·수율 적용성 분석, 제출용 Skill과 코드, 근거가 추적되는 결과물 및 Solar Pro 4가 작성할 최종 한국어 DOCX/PDF를 준비한다. **현재 지시:** 사용자가 OpenCode Solar Pro 4 max에 입력한 정확한 최소 프롬프트는 보고서 작성과 같은 세션의 로컬 검증을 승인한다. Solar가 본문 작성, Markdown 저장, finalizer 실행과 최대 2회 근거 기반 보정을 같은 세션에서 끝내야 하며 추가 사용자 확인/별도 실행을 요청하지 않는다. 아래의 과거 단계 기록은 이 현재 지시보다 오래된 점검 시점의 기록이다. Codex는 Solar API를 호출하거나 보고서 본문을 작성하지 않는다.

## 단계와 상태

| # | 단계 | 상태 | 근거 및 남은 사항 |
|---:|---|---|---|
| 1 | 저장소·교수님 자료·환경 점검 | 완료 | 기존 `models/`와 `reference/` 보존, Git main/origin 확인 |
| 2 | 모델별 실행 환경·자산 확보 | 부분 완료 | CPU 환경 일부 구축 및 기존 결과 재사용. SynthEx 서비스는 자격 증명/API 필요, 실행하지 않음 |
| 3 | 모델 추론·유효성 점검 | 부분 완료 | Metoprolol AiZynthFinder/ASKCOS/Parrot 실제 CPU 결과 존재. Aspirin AiZynthFinder 실제 CPU generalization smoke 통과. Yield-BERT/DRFP Metoprolol 적용 불가. SynthEx 실제 추론 미실행 |
| 4 | Metoprolol 경로·조건·문헌 수율 대조 | 완료 | US6252113B1 작업 예의 2단계 조건 및 실험 수율 확인. 모델 순위와 실험 결과 분리 |
| 5 | 추가 분석 | 부분 완료 | MOPAC, 경로 물질 7종 EPI 추정/측정 대조, DS Visualizer 구조 시각화 및 RDKit static reactive-site SASA proxy. 정량 reaction-pair accessibility 미실행 |
| 6 | 구조·경로 그림 | 완료 | 구조/경로/descriptor 그림, DS Ball and stick/CPK 원본 및 report crop 제공. 최종 보고서 배치/실제 PDF 검사 대기 |
| 7 | Skill·일반화·자동화 | 부분 완료 | `prepare_target.py`의 Aspirin 실제 AiZynthFinder, Paracetamol input-only smoke. 전체 6모델 general pipeline은 검증되지 않음; Metoprolol evidence builder 전용 |
| 8 | 깨끗한 환경 재현성 | 부분 완료 | 고정 evidence 환경의 과거 `pip check`/Metoprolol evidence 검사 기록과 이번 EPI 7종 SHA/schema 검사 통과. 모든 모델을 fresh clean clone에서 end-to-end 재실행한 것은 아님 |
| 9 | DOCX/PDF 생성·20쪽 검사 | 형식 통과; 수치 감사 미통과 | 최신 Markdown에서 DOCX/PDF 재생성. PDF 10쪽, images=4, tables=22, paragraphs=191; package validator 통과. check_numbers.py는 303건 중 106 실패(exit 1), 완전 QA 미통과 |
| 10 | 채점 기준 자체 감사 | 내용 일부 확인; 수치 QA 미완료 | 핵심 화학 정체성, 단계 대응, URL, SynthEx 구분 static audit 통과. checker의 단위/물질/단계 및 인용 실패는 로그에 공개, 모든 106건 개별 수동 판정은 미완료 |
| 11 | Local commit and conditional GitHub push | Complete | Security scan passed; five cumulative commits pushed to origin/main; remote SHA matched local `2747a355dbd6fca86994092e2f7e191578f372b6`. |
| 12 | 최종 Solar Pro 4 보고서 | 파일 생성; 제한으로 검증 중단 | 사용자가 API request limit로 중단했다고 보고. 최신 Markdown 백업, DOCX/PDF 생성 및 PDF 10쪽 검사 완료. Content/package pass, numeric audit fail 106/303; Solar 재호출은 하지 않음 |

## 증거·화학 원칙

- 원본 모델 결과와 원시 출력을 보존한다. 실제 실행, 예측 실패, 자산/의존성 부재, 미실행을 구분한다.
- planner/조건 순위 점수는 수율이 아니다. 학습 범위 밖 수율 모델 값은 유효 예측으로 제시하지 않는다.
- 특허 수율은 문헌 실험값으로 분류하고 모델 추정값과 혼합하지 않는다.
- Metoprolol free base, 지정되지 않은 입체화학을 현재 분석 대상으로 한다. 최종 보고서 생성 전후 수치·출처를 자동 검사한다.
- EPI Suite의 성공 응답도 정확도를 뜻하지 않는다. 추정값은 측정값과 같은 분자형태·압력에서 비교하고 크게 어긋나는 물질은 process decision에 사용하지 않는다.
- 다른 물질의 input-only smoke, 단일 AiZynth route smoke, 전체 6모델 workflow 재현성을 서로 구별한다.
- 외부 저장소, 가상환경, 자격 증명, 가중치/학습 데이터는 Git에서 제외한다. 제출 코드, Skill, 결과, 그림, 보고서, 재현 문서는 포함한다.
- 데이터마이닝 프로젝트 및 교수님 원본 ZIP/압축 해제본을 수정하지 않는다.

## 사용자 조치가 필요한 남은 항목

- Discovery Studio Visualizer 다운로드 페이지는 등록 양식을 요구한다. 개인정보/계정 절차 없이 설치를 진행하지 않았다.
- Pi/Feynman/OpenCode의 Skill 검색은 확인했지만 실제 모델 응답은 provider 인증이 없어 미실행이다.
- 최종 보고서는 Solar Pro 4가 Skill을 읽고 생성해야 한다. 명시적 허용 및 사용 가능 상태 이전에는 호출하지 않는다.

## Verified follow-up (2026-12-16)

- The user-approved Solar Mini 4.5 high small JSON test completed once: 33,253 input, 1,178 output, 6,951 reasoning tokens; OpenCode-reported cost $0.0065769; 28.93 s; 10/10 manual rubric. Solar Pro 4 and the other two reasoning cells remain unrun and require individual approval.
- Historical checkpoint: only fixture PDF conversion had been completed at that time. The later user report exists; current generation/finalization instructions are in SKILL.md and the latest PROGRESS section.

## Reasoning comparison and PDF pagination stress test (2026-12-16)

- Mini 4.5 high and Pro 4 high small JSON tests are complete with identical frozen inputs; manual rubric scores are 10/10 and 9/10. Pro missed only the simulated SynthEx offline-demo versus live-inference distinction. Token, cost, timing, exact model and settings are in the per-run JSON records. Both max tests remain pending separate approval; no final report was generated.
- PDF fixture verification passed for five pages with four tables, structure images, explicit page breaks and tested chemical-symbol code points. The 21-page boundary fixture was rejected by the <=20 validator. Reproducible source fixtures are under `logs/pdf_fixtures/`; final PDF validation must run on the actual generated submission pair.

## Solar Pro 4 max reasoning cell (2026-12-16)

- Approved Pro 4 max test completed once on identical frozen inputs. Score 9/10; the SynthEx offline-demo versus live-inference distinction was again omitted. All four reasoning cells are complete once each; no further Solar call is authorized by these tests.
- Historical reasoning-test checkpoint; report status and authorization are governed by the latest current-session instruction, not this earlier pending note.


## Four-cell reasoning comparison complete (2026-12-16)

- Mini 4.5 max completed with 10/10 and explicitly distinguished the simulated SynthEx offline demo from live inference. All four cells used identical frozen inputs; per-cell results and cumulative usage are in the reasoning comparison report/logs.
- Recommend Pro 4 max for final report generation only because Pro 4 is the mandated report author and max matches the professor's grading environment. This recommendation is assignment-aligned, not a claim of superior empirical performance. Historical checkpoint: a separate approval was requested at that time; the current exact prompt authorizes the active Solar session to generate and validate the report.
- A matplotlib comparison graph, reproducible generator, and local Skill requirements audit were added. Skill audit passed 13/13; Edge PDF test procedure remains in Skill.

## Final submission readiness and remaining bonus work (2026-12-16)

- [x] Rubric and extracted professor example re-audited; findings and required/bonus status summarized in `report/final_submission_readiness_2026-12-16.md`.
- [x] Discovery Studio user-install path, registration boundary, prepared MOPAC SDF identity, and safe 3D visualization procedure documented. No registration/install or actual Visualizer run was performed.
- [x] Existing EPI route-material estimates and their measured-value comparisons/limitations audited. No new EPI service calls; estimates must not be presented as measured properties or standalone process recommendations.
- [x] OpenCode/Pi/Feynman Skill discovery/runtime status separated from actual model-run status. Cross-harness inference remains unavailable until user configures an approved provider.
- [x] Final evidence manifest preflight: 44 paths checked, none missing. Canonical Skill audit 13/13. These checks do not constitute a clean-room full-model rerun or prove Solar UI access.
- [ ] User completes optional Discovery Studio registration/install and confirms SDF import/3D visualization if pursuing this bonus.
- [ ] Active OpenCode Solar Pro 4 max session generates and validates Markdown/DOCX/PDF in the same session under the exact minimum prompt; no additional approval or separate run is required.
- [ ] Final submission files and final security review/commit after report generation.

## Discovery Studio images and static site-exposure review (2026-12-16)

- [x] Confirmed BIOVIA Discovery Studio 2025 Client 25.1.0 from Windows installed-app metadata.
- [x] Validated the user-provided Ball and stick and CPK PNGs. The actual filenames had doubled `.png.png`; originals preserved byte-for-byte, correctly named copies made, and separate report crops generated.
- [x] Recorded DS as visualization-only. Installed menu metadata and official product docs indicate the built-in solvent-accessibility task is for protein residues; no small-molecule reaction accessibility score was claimed.
- [x] Reused four existing MOPAC PM7 geometries to calculate a separate RDKit/FreeSASA static per-site SASA proxy and export SDFs for inspection. No MOPAC rerun; no DS SASA or reaction-trajectory calculation.
- [x] Updated evidence index/manifest and Skill guidance. Input preflight now checks the expanded evidence graph (59 paths).
- [x] Pre-push security scan passed (22 files, 468,176 bytes, max 73,958; no secrets, personal profile paths, excluded trees, or oversized files); local commit `79ca548` pushed to the existing origin and remote/local SHA matched.
- [ ] Continue to hold Solar API and final report generation until separately authorized. Do not modify the Data Mining project.

- [x] Record harness provider support/auth boundaries and prepare a credential-free Pi Solar provider template; Feynman Pro-class restriction documented.
- [x] Re-ran clean-clone input/Skill checks and RDKit/FreeSASA; .gitattributes preserves MOPAC raw-file hashes and both derived output hashes matched tracked originals.
- [ ] Current Solar report-author session writes the report and invokes `finalize_report.py`, then confirms actual PDF page count <=20; Codex must not call Solar or write final prose.
- [x] Add and fixture-test fail-fast report finalization; document the prior checker argument failure and build HACL evidence/draft files.

## Post-generation final audit (2026-12-16)

- [x] User-generated Solar Pro 4 max Markdown/DOCX/PDF files verified present and SHA-256 recorded. PDF format validator passed at 12 pages with 4 images, 21 tables, and 178 paragraphs.
- [x] Audited the 183 checker flags by evidence category and source meaning/units. No value disagreement found in those source comparisons, but `check_numbers.py` remains exit 1 and must not be bypassed.
- [x] Identified material content problems: peroxide structure/name mismatch in the AiZynth route, stale OpenCode/PDF status statements, and absent official URLs for all six source models.
- [x] Updated canonical Skill, README, PROGRESS, submission index, HACL evidence/draft, and quality audit. Report prose was not edited; no further Solar API call occurred.
- [ ] Active Solar Pro 4 max session regenerates from the short prompt and corrects audit findings from evidence in the same session, up to two repair rounds; no additional approval is required.
- [ ] User completes HACL personal fields, self-assessment, final confirmation, and signature; then submit the corrected document and repository link.


## Last pre-regeneration gate — 2026-12-16

- [x] Quality-audit findings encoded in Skill, content validator, evidence-aware number auditor, finalization pipeline, and manifest.
- [x] Original Solar outputs archived for before/after comparison; fixture suite and manifest preflight pass.
- [ ] Active Solar Pro 4 max session regenerates the report, runs both claim audits, converts DOCX/PDF and confirms actual PDF <=20 pages before submission.
- [ ] Complete HACL personal fields/check boxes/signature and final GitHub security/push verification.


## Current final-report execution ruling (2026-12-16)

The exact short prompt is the user authorization for the active OpenCode Solar Pro 4 max session to write the report and complete local conversion/verification in the same session. Do not ask for another approval, require a separate OpenCode run, or instruct Codex to call Solar. Apply the existing fail-closed content and numeric audits; Solar may make at most two evidence-grounded edits to its own Markdown and rerun the local finalizer. Any unresolved error is reported exactly without altering evidence or fabricating a pass. Prior “awaiting approval” checklist entries are historical and superseded.
