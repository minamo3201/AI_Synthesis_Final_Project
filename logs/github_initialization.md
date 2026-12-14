# GitHub 초기 설정 및 사전 업로드 점검 로그

- 프로젝트 루트 확인: [PROJECT_ROOT] (이름 `AI_Synthesis_Final_Project` 확인).
- 새 Git 저장소 초기화, 기본 브랜치 `main` 확인.
- `origin`을 https://github.com/minamo3201/AI_Synthesis_Final_Project.git 로 설정. push는 하지 않음.
- 교수님 예시의 SKILL.md 및 후처리 스크립트 4개를 `skill/synthesis-report/`로 복사해 추적 대상으로 둠.
- `models/` 외부 저장소와 `reference/` 예시 원본/압축 해제본을 ignore하고, 빈 참조/results 디렉터리용 .gitkeep 유지.
- `results`, `report`, `skill`, `logs` 경로의 제출 파일은 ignore 예외로 확인.
- 제출 전 경로/파일 목록, 총 바이트, 비밀키 패턴, 개인 정보 패턴 검사 후 첫 커밋 예정.

## 보안 점검 및 초기 커밋 준비 상태

- Stage 대상 15개, 총 89,283 bytes (0.085 MiB). 대용량 파일 없음.
- 무시 동작 확인: `models/`의 외부 clone, `reference/`의 예시 ZIP/압축 해제본, `.venv`, `.env`, checkpoint/weight 확장자 제외. 예측 JSON/CSV, 보고서 PNG/PDF, Skill Python, 로그는 추적 대상으로 확인.
- 실제 민감정보 검사: API token/private key/password assignment 0건, 이메일 주소 0건. 사용자 절대경로 1건을 발견해 프로젝트 계획 문서에서 제거. 로그의 로컬 사용자 경로도 일반화.
- Git author identity가 전역/로컬에 설정되지 않아 Git이 자동 생성하려는 로컬 PC 사용자/호스트 식별자를 사용하지 않도록 커밋을 보류함. author name과 email을 지정하면 main 초기 커밋을 생성할 준비가 됨.
- origin은 요청 URL로 설정됨. push하지 않음.
