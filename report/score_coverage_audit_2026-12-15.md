# 교수님 채점 기준 커버리지 점검

작성일: 2026-12-15. 현재 산출물에 대한 갭 점검이며 점수 예측은 아니다.

> Historical snapshot from before report generation. Any “await approval/not generated” status below is superseded: the active OpenCode Solar Pro 4 max session is now authorized by the exact short prompt to author and locally validate the report without another approval or session.

| 배점 영역 | 확인된 증거 | 남은 작업 및 위험 | 상태 |
|---|---|---|---|
| 합성 정보 다양성 (30) | AiZynthFinder CPU가 세 후보를 검색했고, Parrot CPU가 문헌 검토된 Lidocaine 1단계와 Metoprolol 2단계를 대상으로 조건 top-k를 생성했다. 실제 실행 파일과 환경·해시가 저장되어 있다. | ASKCOS는 Docker Engine 부재로 미실행. SynthEx는 공식 offline simulated demo와 체크포인트 검증만 통과했으며 대상 물질 추론은 아니다. 실제 SynthEx 계획은 Gemini 인증·비용 확인 전 호출할 수 없다. 두 수율 모델은 후보 반응 밖의 훈련 범위 때문에 후보 수율 미실행. | 부분 완료 |
| 보고서 가독성 및 화학 구조 이미지 (30) | 세 후보의 구조 그림과 모델 benchmark 그림/표가 결과 폴더에 있다. 후보별 route/조건 비교, 문헌 불일치와 모델 한계가 Markdown에 정리되어 있다. | 확인된 제출 대상의 최종 구조 및 단계별 반응 경로 그림은 아직 없다. ASKCOS 결과가 없고 최종 약물도 사용자 미확정이다. DOCX/PDF 및 20쪽 이하 검증도 미실행. | 부분 완료 |
| Skill 활용 보고서 재현성 (20) | 프로젝트 Skill, 독립 실행 환경/실행 스크립트, 후보 입력, 모델 출력, 상태 파일, 벤치마크 및 기록이 있다. | 같은 Skill 입력→수집→표/그림→보고서 자료 pipeline 전체를 재현 검사하지 않았다. 오류·미실행 분류와 입력 검증을 확인할 필요가 있다. Solar Pro 4가 Skill을 읽고 최종 보고서를 생성해야 하며, quota가 풀리고 사용 승인 전에는 해당 산출물을 만들 수 없다. | 부분 완료 / 승인 대기 |
| 추가 분석 (20) | OpenCode 실행 파일 및 1.19.6을 확인했다. WSL 사용자 공간에서 MOPAC 23.2.6을 설치해 Metoprolol과 네 관련 분자의 CPU PM7 기체상 최적화를 순차 완료했다. 공식 접근 조건도 조사했다. | OpenCode 동일-Skill run은 provider/API 설정과 잠재적 비용 때문에 하지 않았다. Pi/Feynman, EPI Suite, BIOVIA Discovery Studio는 현재 설치 흔적이 없다. MOPAC은 분자 descriptor/geometry만 계산했으며 반응 장벽이나 물성 BP/MP 분석은 아니다. EPI Suite는 Windows installer/system change, Discovery Studio는 등록/로그인 필요. | 부분 완료 |

## 점수와 무관하게 제출 전 필요한 항목

1. Docker Engine이 설치·실행된 뒤 기존 ASKCOS smoke runner를 한 번 실행하고 출력·상태·로그를 검증한다.
2. SynthEx live run은 Gemini API 자격 증명 및 비용 승인을 얻기 전 미실행으로 계속 표시한다. Offline demo와 실제 추론을 혼동하지 않는다.
3. 후보 수율은 현재 확인된 checkpoint로 산출하지 않는다. 다른 반응 범위를 가진 검증된 데이터/checkpoint가 발견되지 않으면 `not applicable / not run`을 유지한다.
4. 사용자에게 최종 후보 확인을 받고, 그 다음에만 최종 후보의 구조/반응 경로 그림과 보고서 자료를 고정한다.
5. 자동 결과 수집 및 figures 생성 절차를 실제 결과에 대해 검증하고, Skill만 수정해 보고서 생성 입력을 개선한다.
6. Solar Pro 4 한도와 사용자 승인을 확인한 후 Skill 기반 DOCX/PDF를 생성하고 20쪽 이하를 검증한다. 보고서 문장 직접 편집은 하지 않는다.
7. 유료·계정 필요 없는 추가 분석 중 실제 가능한 것만 수행한다. MOPAC 기체상 계산은 완료했으며 보고된 열형성값으로 반응에너지를 만들지 않는다. EPI Suite/Discovery Studio/OpenCode harness/Pi/Feynman은 각자의 설치·계정·비용 조건이 충족될 때까지 미실행으로 기록한다.

도구별 조회 날짜, 명령 및 한계는 `logs/yield_scope_and_score_audit_2026-12-15.md`와 앞선 환경 조사 로그를 참조한다.
