# 채점 기준 대비 자체 감사

감사일: 2026-12-16. 대상: 사용자가 확정한 Metoprolol free base. 점수는 추정하지 않는다. 예시 폴더의 결과는 교수님 예시이며 우리 실행 결과와 섞지 않았다.

> **Historical rubric checkpoint:** this audit predates the final report and the current active Solar author session. Statements below that the report/PDF do not yet exist describe only that checkpoint. The exact minimal prompt authorizes the active OpenCode Solar Pro 4 max session to generate and locally validate the report now; the report-audit instructions in `AGENTS.md` and `skill/synthesis-report/SKILL.md` govern current execution.

| 배점 항목 | 확인된 근거 | 현재 충족도 | 보완 필요 |
|---|---|---|---|
| 합성 정보 다양성 (30) | AiZynthFinder 실제 CPU 경로, ASKCOS·Parrot 실제 CPU 조건, 특허 US6252113B1 단계별 조건·수율. Yield-BERT/DRFP의 분리된 공식 데이터 benchmark | 부분 | SynthEx live 경로 예측이 없다. Yield-BERT/DRFP는 이 반응에 학습 범위가 맞지 않아 유효 수율을 내지 않았다. AiZynth 경로의 분류 라벨은 미인식/가정 한계가 있다. |
| 보고서 가독성·구조 그림 (30) | 구조 PNG, 두 단계 경로/조건 그림, PM7 descriptor 및 3D 좌표 그림, 표와 출처가 든 비교 자료 | 부분 | 최종 Solar Pro 4 보고서·DOCX/PDF가 없다. 제출용 문서의 편집·페이지 구성과 실제 PDF 20쪽 검사가 아직 없다. |
| Skill 활용 재현성 (20) | canonical Skill, 모델별 runner와 lock, 결과 manifest, 해시/수치 검사, Aspirin input-only smoke, Metoprolol 기존 raw 근거 재검증 | 부분 | 새 clean 환경에서 기존 증거 후처리는 통과했지만, 전체 6모델 inference를 빈 clone에서 재현한 end-to-end 통과는 아니다. 모델별 외부 weight/data·Docker/WSL 의존성, SynthEx 인증 및 상업 API 경로가 있다. 하네스의 LLM Skill 실행도 provider 부재로 미실행. |
| 추가 분석 (20) | 기존 MOPAC PM7 실행, EPI Suite web beta Metoprolol 및 7개 반응물/중간체/용매 실제 estimate, OpenCode/Pi/Feynman 설치·diagnostic | 부분 | Discovery Studio 미설치/미실행. EPI는 일부 작은 물질에서 큰 오차를 보여 상온 상태나 공정결정용으로 신뢰할 수 없다. 하네스 model-call 비교 미실행. |

## 교수님 예시 및 Skill 요구사항

- 예시의 README는 제출 보고서 작성 주체가 Solar Pro 4이며, 예시 결과는 수업 중 준비된 Propranolol 결과를 발췌한 것으로 명시한다. 예시에서 모델 실행 코드는 제공되지 않고 후처리 코드 4개만 실행 확인했다고 쓴다. 본 프로젝트는 이를 따라 raw/derived, status, 실패를 별도로 유지한다.
- 예시 구성요소(README, SKILL.md, input/names/summary, raw model outputs, 후처리 scripts, 보고서 Markdown/DOCX/PDF)를 추출된 참조 폴더에서 확인했다. 교수님이 제공한 원본 ZIP은 `reference/` 아래에서 찾지 못했다. 추출 copy만 읽었다.
- 본 프로젝트는 여섯 공식 URL, commit, 환경, 실제 상태, input/output, checkpoint/data 정보 중 확인된 값을 `results/metoprolol/model_versions.json` 및 asset manifests에 기록한다. 일부 SynthEx live checkpoint/API 값은 대상 실행 미실행으로 해당 상태를 명시한다.
- 물질 입력의 유효성 검사는 `prepare_target.py`에서 수행된다. Aspirin은 입력·workspace·2D 구조 생성만 테스트했으며 모델은 모두 `not_run`이다. 이 검사는 범용 입력 경로 테스트이며 일반 물질의 전체 모델 pipeline 검증이 아니다.
- `build_metoprolol_evidence.py`는 실제 Metoprolol ASKCOS/MOPAC raw 경로와 경로 문자열에 종속된 전용 후처리기다. 이 코드를 범용 파이프라인이라고 주장하지 않는다.
- clean pinned environment에서 `pip check`, Aspirin input-only preparation, Metoprolol hash validation/derived outputs, MOPAC coordinate export, DOCX fixture checks가 확인됐다. 외부 clone/weights/모델별 환경에서 모든 6개 model inference를 한 번에 재현한 통합 실행은 아직 없다.
- DOCX converter는 supporting document로 시험했고 package validator는 fixture PDF 1쪽 통과, 21쪽 거부를 보였다. 실제 최종 보고서 PDF를 만든 적 없고 renderer를 찾지 못했다.

## 남은 필수 작업 순서

1. 아래 `final_skill_readiness_audit_2026-12-16.md`의 사용자 환경 체크리스트대로 하네스 provider 인증·Discovery Studio 다운로드 중 필요한 단계만 사용자 직접 진행.
2. 현재 모델별 상태를 유지한 채 가능한 누락 추론이 필요한지 교수님 rubric/비용 제한에 맞춰 판단. API 자격 증명이나 비용을 프로젝트에 저장하지 않는다.
3. Solar Pro 4가 Skill과 evidence 자료를 읽어 최종 Markdown 보고서를 생성한다. Solar 호출 전에는 사용자 확인이 필요하고 현재 호출은 금지 상태다.
4. `check_numbers.py`, Markdown→DOCX, 신뢰 가능한 PDF renderer로 변환, `validate_report_package.py --max-pages 20 --require-visuals` 실행.
5. 사용자가 실제 제출 상태를 확인한 후 남은 파일을 커밋하고 보안 검사한다.
