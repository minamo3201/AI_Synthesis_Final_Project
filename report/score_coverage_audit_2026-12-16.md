# 교수님 채점 기준 대비 누락 점검

작성일: 2026-12-16. 완료 표시는 이 프로젝트의 실제 증거가 있는 경우에만 사용한다. 배점별 예상 점수는 산출하지 않는다.

| 기준 | 현재 증거 | 상태 / 남은 일 |
|---|---|---|
| 합성 정보 다양성 (30) | AiZynthFinder CPU 경로 탐색, Parrot CPU top-k 조건, ASKCOS Docker CPU 실추론(두 Metoprolol 단계), 특허 실험 조건 및 단계별 보고 수율이 있다. DRFP/Yield-BERT benchmark와 applicability audit도 있다. | 부분 충족. SynthEx는 공식 offline demo만 완료, live API 미실행. 후보 경로 단계와 reagent availability에 대한 화학 검토 강화 필요. |
| 가독성·화학 구조 이미지 (30) | 후보 구조 이미지, AiZynth route 결과, 두 단계 Metoprolol route 그림, MOPAC descriptors figure와 조건 비교표가 있다. | 부분 충족. 최종 target confirmation, 통일된 보고서 layout, 이미지 크기/캡션 및 PDF 렌더 검사 필요. |
| Skill 보고서 재현성 (20) | canonical `skill/synthesis-report/SKILL.md`, 모델 runner, input, raw outputs, status/hash, evidence-building script 및 OpenCode discovery config가 있다. OpenCode registry만 offline 검증. | 부분 충족. Pi/Feynman runtime 미설치/미실행. 모든 결과 수집부터 20쪽 이하 final DOCX/PDF까지 end-to-end 검증 미완료. 최종 prose는 Solar Pro 4가 Skill을 읽고 작성해야 하며 호출은 승인 대기. |
| 추가 분석 (20) | MOPAC 23.2.6 PM7 CPU calculation 5종 및 hash/완료 검증, descriptor figure. | 부분 충족. EPI Suite web beta와 BIOVIA viewer는 실행/계정 접근 미확인. OpenCode discovery만 확인; Pi/Feynman comparative run 없음. |

## 과학적 적용 가능성·수율

- ASKCOS와 Parrot은 두 문헌 반응에 조건을 반환했으나 점수는 내부 순위 지표이며 수율이 아니다. 실제 조건과 수율의 근거는 특허 본문이다.
- US6252113B1은 첫 단계 intermediate를 이론 수율 80%/GC purity 98%, 다음 단계 metoprolol base를 이론 수율 약 95%/purity 96%로 보고한다. US20090247642A1의 metoprolol succinate 전체 공정 결과는 개별 단계 수율처럼 취급하지 않는다.
- 검토된 후보 반응은 사용 가능한 Yield-BERT Buchwald–Hartwig HTE checkpoint와 DRFP AZ benchmark의 반응 범위에 들어가지 않아 candidate yield prediction은 `not run / inapplicable`로 유지한다.

## 제출 전 필수 게이트

1. 사용자가 최종 약물을 확인한다.
2. SynthEx Gemini 인증/유료 여부와 사용을 사용자가 별도 승인한다. 승인 전 API 호출 금지.
3. 가능하면 EPI beta와 BIOVIA Visualizer 접근 가능성을 확인하되 계정 등록/개인정보 제출은 사용자 승인 전 하지 않는다.
4. 최종 evidence bundle 및 그림을 확정한 뒤, 사용자가 승인하고 Solar Pro 4 사용 한도가 해제된 경우에만 Skill 기반 최종 DOCX/PDF를 생성한다. 20쪽 이내 검사는 생성 후 수행한다.
5. GitHub push 전 현재 정확한 파일 목록 및 보안 스캔을 보고하고 확인을 받는다.
