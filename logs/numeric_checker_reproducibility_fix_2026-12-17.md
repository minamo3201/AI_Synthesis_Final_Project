# 재현성 보완 작업 기록 — 2026-12-17

## 범위와 보존 확인

- 기준 로컬/원격 커밋은 `59cabe0faa932242ceda647ea5ae993bf8af7fc7`로 동일했다.
- 제출본 Markdown/DOCX/PDF SHA-256은 각각 `2c83555937c09af973fcb4306ce384df19628f7a28fc0695a5273b17c3bdb4cb`, `d9c482a796248b9c3cfb1973eb61b430af2c190e3ec1b1017fda9daa09261819`, `1163eb61644a3bdd74067a290b435b1a3c6b09cd5889ea38f29dc164521b9bdb`로 기준과 일치한다. Solar 작성 본문은 수정하지 않았다.
- Solar API, 모델 실행/설치, 신규 실험은 수행하지 않았다. 변환 산출물 및 fixture는 무시된 `.cache/` 아래에 두었다.

## 수치 검사기 및 Skill

수정 대상은 `skill/synthesis-report/scripts/check_numbers.py`, `skill/synthesis-report/SKILL.md`, `results/metoprolol/normalized/evidence_index.json`이다. checker는 JSON 원문을 객체 전체 문자열로 합치지 않고 필드별 문맥으로 읽으며, 표의 열 제목·셀·행 문맥을 결합한다. 물질/반응 단계/측정 종류/단위가 서로 맞아야 근거를 인정한다. 명시된 K↔°C 변환만 적용한다. 분자식·SMILES, 버전/commit, 식별자, R/F 단계, 표 행 및 그림 차원은 실측 숫자로 오인하지 않도록 분리했다. 오류를 무시하거나 통과로 치환하는 예외 처리는 추가하지 않았다.

감사 로그에서 분류한 문맥 파서 94건, 검색·표현 7건은 위 문맥 구조화, 열·행 파싱, 명시 단위 환산, 지수 표기와 원천 숫자 해석으로 보완했다. 절차/식별자 5건은 절차적 숫자를 과학 측정값으로 취급하지 않되, 사실 주장인 실제 실행 횟수와 쪽수·보정 한도에는 해당 실행 기록 또는 `report_generation` 근거를 요구하도록 했다. 현재 Markdown에는 실제 실행 횟수 2건의 인용 alias 오류 1건과 누락 인용 2건, `20` 정책 숫자의 잘못된 alias 2건이 남아 checker가 실패한다. 이들은 근거 추적성 결함이며 수치의 과학적 오류로 확인된 것은 아니다. 보고서 본문은 사용자가 금지했으므로 변경하지 않았다.

fixture 회귀 검사는 올바른 yield/단계/물질과 표 끝 인용, 389.2 K→116.05 °C 변환을 통과시키고, 같은 숫자 389.2를 °C라고 잘못 표기한 경우, 잘못된 값·물질·단계 및 근거 없는 수치를 실패시킨다. 잘못된 온도 단위는 변환된 값과 일치하지 않아 `value_not_found_in_cited_sources`로 실패한다. 분자식 `C15H25NO3`, `R1/F2`, PyTorch 버전 같은 식별자도 fixture에 포함한다. 실제 보고서 재검사는 263개 사실 수치 주장 중 258개 확인, 5개 실패, manifest 오류 0건이었다. 상세 결과는 `logs/final_report_numeric_audit_repro_fix_2026-12-17.json`에 남겼다. 실패를 자동으로 통과 처리하지 않았다.

## 실행 안내 및 변환

`SKILL.md`에 Windows PowerShell에서 WSL 경로를 `wslpath`로 얻고 `bash -lc` 안에서는 `&&`와 실제 runner 옵션을 쓰는 ASKCOS/Parrot 재현 예시를 추가했다. 과거 WSL 실행 기록과 runner 옵션에 맞춘 안내이며, 이번 점검에서는 ASKCOS `bash -n`과 Parrot `--help`만 확인했다. 모델 추론을 다시 실행한 것은 아니다. 임시 `<user>`/환경 placeholder 및 PowerShell `^` 줄 연결을 제거했다.

`md_to_docx.py`와 `md_to_edge_pdf.py`는 표의 열 개수를 헤더에 맞춰 정규화하고, 넘친 셀을 마지막 셀에 보존하며, 코드 펜스의 줄바꿈을 유지한다. Markdown 원본은 변환 입력으로 읽기만 한다. `.cache` fixture 검증에서 표/인용, 이미지, 다중행 코드, β·°C·Å, DOCX/PDF 텍스트를 확인했고 변환 패키지 검증은 통과했다. 21쪽 fixture는 실제 21쪽으로 렌더링되었고 20쪽 제한 검사에서 예상대로 실패했다. 정식 제출 PDF는 교체하지 않았다.

## 검사 결과

- `test_finalize_report_pipeline.py`: pass, fixture-only, submission Markdown hash unchanged.
- `audit_skill_requirements.py`: 13/13 pass; Solar API calls 0.
- `validate_report_inputs.py --manifest skill/synthesis-report/inputs/solar_report_evidence_manifest.json`: 75개 항목, missing/errors 0.
- 기존 제출본 직접 변환( `.cache/canonical-conversion/` ): package validator pass, 11쪽, 그림 4, 표 22, 문단 191. 이는 재현 fixture 산출물이며 제출 PDF를 대체하지 않는다.
- 기존 제출 PDF: 보존됨, 10쪽. 현재 checker는 위 다섯 인용 문제 때문에 최종 Markdown에 대해 실패 상태다.
- Git diff whitespace check: pass. UTF-8로 수정 파일을 읽을 수 있고 Unicode replacement character는 확인되지 않았다.
- 테스트 실행 중 21쪽 validator 경로를 지정하는 PowerShell 명령에 한 차례 오타가 있었으나 변환 결과를 삭제하거나 덮지 않았다. 경로를 고쳐 재실행하여 예상 실패(21>20)를 확인했다.

## 재생성 판정

기술적으로 Solar Pro 4 max가 최소 프롬프트로 재생성할 준비는 됐다. 기존 결과는 보존되며, 다음 Solar 초안은 checker가 요구하는 실행 횟수와 보고서 정책 근거 alias를 정확히 인용해야 한다. 이 기록은 자동 checker의 남은 실패를 통과로 바꾸지 않으며 현재 제출본을 완전 통과로 선언하지 않는다.
