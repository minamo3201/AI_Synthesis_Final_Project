# AI 신약 유기합성학 기말 프로젝트 사전 점검 로그

- 작업 디렉터리: [PROJECT_ROOT] (확인)
- 상위 경로 목록에서 기존 데이터마이닝 프로젝트를 식별하지 못함. 그 프로젝트는 열거나 수정하지 않음.
- 현재 프로젝트 루트는 Git 저장소가 아님 (`git status`: not a git repository).
- 생성 폴더: reference, models, skill, results, report, logs
- Python 확인: 3.12.10
- Conda 확인: 명령을 찾을 수 없음
- Git 확인: 2.56.1.windows.1
- RAM: 15.69 GB
- C: 드라이브: 여유 126.19 GB, 사용 89.88 GB
- GPU: Intel Iris Xe Graphics (통합 그래픽); NVIDIA/CUDA 환경 변수 미확인

## 저장소 다운로드 및 조사

- AiZynthFinder: shallow clone 성공, master, 21ff546d5f22331b078390a2f12dc04defc3f39c.
- SynthEx: submission 브랜치 shallow clone 성공, e4ff392ef0e9bdd58799922444901d6e76e5e6fd.
- ASKCOS context_recommender: shallow clone 성공, main, d3422bf7681d6dd62abec214ac2ddbb319d6031f. GitLab이 .git URL로 리다이렉트함.
- Parrot: shallow clone 성공, master, 0fb2325567e21011589641544e32427c8244e2a9.
- drfp: shallow clone 성공, main, f3b713446a3c869d56d1f40ae4884e5ade796c83.
- rxn_yields: clone 명령이 실행 중인 상태를 지속함. `.git` 초기화 후 pack/refs 다운로드가 완료되지 않아 파일, 브랜치, 커밋을 확인할 수 없음. 후속 fetch도 git shallow.lock 잠금으로 실패함. 원인 추정하지 않음. 별도 Git 프로세스가 계속 실행 중으로 관찰됨. 안전하게 프로세스를 강제 종료하거나 내부 `.git`을 지우지 않음.
- 최초 PowerShell 일괄 clone 시도는 실행 전 정책에서 거부됨. 단일 git clone으로 다섯 저장소는 성공.

## 제한 사항

- README/환경 설정 파일에서 명시적으로 확인 가능한 내용만 정리. 불명확한 항목은 최종 요약에서 미확인으로 표시.
- 어떤 패키지도 설치하지 않았으며, 가중치/모델 데이터도 내려받지 않았고 모델을 실행하지 않음.
## Clone 상태와 상세 조사 로그

- 여섯 저장소의 origin, 현재 브랜치, HEAD를 기록하고 최종 확인함.
- `rxn_yields` 초기 clone 단계가 지연되었으나 master HEAD d9e6b87ce1b881978490d68bfc00021e3b48127a, 440 tracked paths, clean status 확인.
- 앞서 관찰된 일시적인 staged deletion 상태는 clone 프로세스 진행 중이었으며 최종 확인 시 사라짐.
- `rxn_yields` 자체 README에 trained_models/ 경로가 있고, 최종 조사 시 tracked 경로로 확인. 루트 .gitignore는 상위 프로젝트의 `/models/*` 전체를 무시하므로 중첩 저장소 및 모델 파일을 상위 프로젝트에서 추적하지 않음.
- drfp pyproject가 Windows classifier를 포함하지만 이는 OS 실행 테스트 증거가 아님.
- context_recommender의 Python 세부 버전은 확보한 README/메타데이터에서 미확인. 문서의 CPU는 Docker/Singularity 컨테이너 사용 기준.
- SynthEx .env.example 및 instructions.md는 Gemini API key 필요성을 명시함. 호출별 비용은 문서에서 확인하지 못함.

## 교수님 예시 ZIP 분석 및 설치계획 기록 (2026-12-04)

- ZIP이 `reference/`에 없어 사용자 Downloads에서 `ai_synthesis_final_project_example.zip`을 찾음. SHA256 `C08CCC4DBD67BEE08C82178A1ED5FD49ACD2D8DEBDB2E2C00992697844F46791`; 원본은 읽기만 하고 `reference/ai_synthesis_final_project_example/`에 압축 해제.
- archive inventory에서 31 files/1,062,663 bytes 확인. README, SKILL, model_versions, raw model results, postprocessing scripts, report 산출물 모두 열어 조사.
- 첫 PowerShell Get-Content 결과는 콘솔 codepage 때문에 한글이 깨져 보임. 파일은 UTF-8로 Python에서 다시 읽어 정상 확인. 첫 Python 출력 시 cp949 인코딩으로 UnicodeEncodeError가 났으나 stdout UTF-8 설정 후 정상 출력. 파일 변경이나 데이터 손실 없음.
- 공식 예시 README에 모델 raw outputs는 이전 수업 준비 때 실제 실행한 원본 발췌이며 ZIP에서는 재실행 안 했다고 명시. 모델 실행 코드 5개는 제공되지 않고 후처리 코드 4개만 제공된다는 사실 확인.
- 모델 실행 상태: AiZynthFinder true; SynthEx false; ASKCOS true 및 두 입력 status real_inference; Parrot true; Yield-BERT true; DRFP true. SynthEx 외부 Gemini 실행 미시도.
- 예시/현재 commit mismatch: ASKCOS 예시 `6c5155f5e09e94b2da0d9f29ba2cd0bb91fb72f4`, current `d3422bf7681d6dd62abec214ac2ddbb319d6031f`. rxn_yields sample commit absent. DRFP sample commit absent, package version 0.3.7.
- 현재 Parrot outputs에는 `.keep`만 있고 dataset/source_dataset와 pretrain_data 안에 파일 없음. 따라서 model weights/data download absent. Current rxn_yields selected checkpoint exists; size 25.52 MB. Current drfp AZ gzip dataset exists; size 2.06 MB. External asset/download sizes not published in consulted README/scripts; explicitly marked unknown, not guessed.
- 공식 ASKCOS model download script URLs inspected (Dropbox v1/v2 tar.gz). Parrot README Google Drive asset URLs/IDs inspected. AiZynthFinder README Figshare links inspected. No requests/downloads issued.
- Current root `.gitignore` inspection: `/models/*` exclusion, no results/report/skill exclusion; global `*.pkl`/`*.bin`/archives may exclude evidence if placed under results/report. Root is not Git repo, so git check-ignore actual check unavailable.
- Official Docker Desktop Windows/WSL2 and uv docs browsed and linked in plan; no tools installed.
- No package installation, model-weight download, model inference, drug selection, or final chemistry report generation occurred. New file is planning/research document only.
