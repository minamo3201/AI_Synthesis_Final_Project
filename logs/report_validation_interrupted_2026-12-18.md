# Solar 보고서 최종화 중단 검증 — 2026-12-18

## 실행 정보와 보존

- 사용자가 보고한 대로 Solar Pro 4 max가 최소 프롬프트로 `report/metoprolol_final.md`를 갱신한 뒤, 최종 검사/변환 전에 응답을 종료했습니다. 프로젝트에는 오늘 실행의 session ID, 입력·출력·reasoning token 수, 비용 또는 API 호출 수를 확인할 독립 telemetry가 없습니다. 해당 값은 추정하지 않았습니다.
- 최신 Markdown: 49,724 bytes, SHA-256 `ea68fcb7a350df61bc1e34a86ee5fe6c37666e5f6a7bb0be26870060b5bb8c8b`, 작성일 본문 2026-12-18. 원문을 그대로 `report/archive/2026-12-18/pre_validation_20261218_201928/metoprolol_final.md`로 복사하고 해시를 대조했습니다.
- 기존 DOCX/PDF도 finalizer 재실행 전에 같은 archive 디렉터리에 보존했습니다. DOCX SHA-256 `d9c482a796248b9c3cfb1973eb61b430af2c190e3ec1b1017fda9daa09261819`; PDF SHA-256 `1163eb61644a3bdd74067a290b435b1a3c6b09cd5889ea38f29dc164521b9bdb`. 이 둘은 2026-12-16 산출물이며 최신 Markdown과 같은 버전이 아닙니다.
- 기존 일관된 제출본도 기준 커밋 `5336c2b6b7bcfdebfaabf4cba84485492984c7fa`에서 Markdown을 복구하고 기존 DOCX/PDF를 묶어 `report/archive/2026-12-18/prior_submission_5336c2/`에 별도 보존했습니다. archive manifest SHA는 원래 2026-12-16 출력 기록과 일치합니다.

## 최신 Markdown 상태 및 변경 요약

- 비어 있지 않고 UTF-8로 읽혔습니다. 내용 preflight는 모델 6개, identity 7개, crosswalk 9개를 확인했고 정적 오류 0건으로 통과했습니다. 그림 참조 4개 모두 존재하고, Markdown 표 22개, fenced code block 12쌍(24 fences)이 있습니다.
- 이전 본문 대비 날짜와 Solar 모델 식별자, 모델별 branch/commit 표기, reasoning 비교 토큰/비용 표, Parrot 결과 alias, 일부 EPI 문헌 수치·편차 설명, 화학 명칭 설명 및 자잘한 오탈자가 갱신되었습니다. 상세 원문 diff는 현재 작업 트리에서 확인할 수 있습니다. Codex는 Solar 작성 본문을 수정하지 않았습니다.
- 아직 ASKCOS/Parrot 재현 블록에 `/mnt/c/Users/<user>/...`, `<parrot-env>`, `<reviewed-reaction.txt>` 자리표시자가 있습니다. ASKCOS의 Bash 전달 문자열 및 Parrot 입력 경로가 실제 로컬/WSL 경로로 치환되지 않았으므로 복사 실행 가능한 명령이 아닙니다. AiZynthFinder와 finalizer 블록은 PowerShell 코드 펜스 안에서 `^`를 줄 연결자로 사용하고 있어 그대로는 유효한 PowerShell 재현 명령이 아닙니다. 이는 실제 재현성 결함이며, 이 검증에서는 모델 명령을 실행하지 않았습니다.

## 실제 검사

1. `validate_report_content.py` 실행: **passed**, errors 0.
2. 개선된 `check_numbers.py` 실행: **failed**, 269 claim 중 267 verified, 2 failed; manifest error 1. 전체 numeric audit JSON은 `logs/final_report_numeric_audit_2026-12-18_post_solar.json`입니다.
   - `logs/solar_reasoning_comparison_2026-12-16/session_telemetry.json`이 `solar_reasoning_comparison_2026-12-16` evidence alias의 missing source로 선언되어 있습니다. 해당 파일은 존재하지 않습니다. 다른 reasoning run/result 파일들은 일부 존재하지만, 이 감사는 잘못된 경로를 임의로 대신하지 않았습니다.
   - Markdown line 508의 `20` 두 건은 20쪽 정책 설명의 숫자이며 inline evidence citation이 없습니다. Checker는 이를 실행 결과나 실험 수치로 오인한 것이 아니라, 프로젝트 정책 숫자의 인용을 요구해 실패시켰습니다. 수치 자체가 틀렸다는 판정은 아닙니다.
3. 통합 `finalize_report.py` 실행은 `python skill/synthesis-report/scripts/finalize_report.py --report report/metoprolol_final.md --dir results/metoprolol --evidence-manifest skill/synthesis-report/inputs/solar_report_evidence_manifest.json --number-audit-json .cache/solar_validation_20261218/finalizer_numeric_audit.json --content-audit-json .cache/solar_validation_20261218/finalizer_content_audit.json --docx report/metoprolol_final.docx --pdf report/metoprolol_final.pdf --max-pages 20 --edge-timeout 120 --settle-timeout 15 --overwrite-derived` 명령으로 실행했습니다. Content audit 후 numeric audit에서 **exit 1**로 종료되었습니다. 최종화 정책에 따라 DOCX 변환, Edge PDF 렌더링, 페이지/시각 검증은 실행되지 않았습니다. 변환을 별도 호출해 실패를 우회하지 않았습니다.
4. 기존 DOCX/PDF package validator: **passed**, PDF 10쪽, 그림 4, 표 22, 문단 191. 이것은 기존 12월 16일 파일의 구조 검증이지 최신 Markdown의 변환 검증은 아닙니다.

현재 감사 JSON:

- `logs/final_report_content_audit_2026-12-18_post_solar.json`
- `logs/final_report_numeric_audit_2026-12-18_post_solar.json`

## 버전 선택과 제출 판정

- 최신 Markdown은 내용 갱신이 있으나 숫자 감사가 실패했고 재현 명령 placeholder/PowerShell 줄 연결 오류가 남았으며, 이에 대응하는 최신 DOCX/PDF가 없습니다. 완성 제출 패키지로 판정할 수 없습니다.
- 기존 10쪽 PDF/DOCX는 내부 구조 검증과 기존 해시가 유효하고 서로 일치하는 기존 제출 버전입니다. 그러나 이전 정밀 감사에서 수치 근거 인용 및 재현 명령 문제를 지적받았습니다. 형식상 제출 가능한 fallback이지만 모든 요구사항을 해결한 버전으로 보증할 수 없습니다.
- 따라서 **최신 세 파일을 함께 제출하는 것은 부적합**합니다. 기존 10쪽 세 파일은 정합한 fallback 패키지로 보존했습니다. 현 상태에서 완전한 최종 제출 준비 여부는 **NOT READY**입니다. 해결에는 missing telemetry 경로와 정책 인용을 바로잡은 Solar-authored Markdown, placeholder 없는 재현 명령, 동일 Markdown에서 finalizer를 통과한 최신 DOCX/PDF가 필요합니다. Solar API 재호출 없이 Codex는 본문을 수정하지 않았습니다.

## 제출/원격 반영

이 단계에서는 검증에 실패한 새 Markdown을 `report/metoprolol_final.md`의 제출본으로 push하지 않았습니다. 감사 로그와 HACL 기록, 최신 Solar 산출물의 archive만 보안 점검 후 별도 커밋/push 대상입니다. 기존 원격 제출 커밋은 로컬 시작 시 `5336c2b6b7bcfdebfaabf4cba84485492984c7fa`와 일치했습니다.
