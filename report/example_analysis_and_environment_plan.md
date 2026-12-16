# 교수님 예시 분석 및 모델별 환경 구축 계획

## 범위와 출처

Original ZIP path: not verified. Earlier notes contain only a placeholder; the archive is absent under the project reference folder. The extracted copy remains preserved.
SHA-256: `C08CCC4DBD67BEE08C82178A1ED5FD49ACD2D8DEBDB2E2C00992697844F46791`
분석 복사본: `reference/ai_synthesis_final_project_example/` (ZIP 원본 수정 안 함)
압축 해제 후 파일 31개, 합계 1,062,663 bytes (약 1.01 MiB). ZIP 내 경로 전부 확인.

README의 핵심 범위 선언: 모델 결과는 수업 준비 때 실제 실행한 출력에서 발췌했으며 이 예시 ZIP에서는 모델을 다시 실행하지 않았다. AiZynthFinder, ASKCOS, Parrot, Yield-BERT, DRFP 모델 실행 코드는 포함하지 않는다. 후처리 스크립트 4개는 예시 폴더에서 실행 확인한 코드라고 README가 설명한다. 이번 조사에서는 어떤 예시 코드도 실행하지 않았다.

## 예시 산출물 구조

- `README.md`
- `skill/synthesis-report/SKILL.md`
- `skill/synthesis-report/scripts/`: `collect_results.py`, `make_figures.py`, `check_numbers.py`, `md_to_docx.py`
- `results/propranolol/`: `input.json`, `names.json`, `step_notes.md`, `summary.json`, `tables/` 4 CSV, `raw/` 12개 JSON/CSV
- `report/`: `report.md`, `report.docx`, `report.pdf`, `figures/fig1_route.png`, `fig2_conditions.png`, `fig3_yieldbert.png`

`SKILL.md`는 물질명/SMILES를 입력받아 경로, 조건, 수율 산출 파일을 구성하고 근거 기반 보고서를 작성하는 재현 지침이다. 수율 숫자가 나와도 학습 범위 또는 입력 성분 형식이 다르면 보고 수율로 쓰지 말라고 구분한다.

### 예시에서 실행한 모델

`model_versions.json`의 `executed`와 원본 결과를 교차 확인했다.

| 모델 | 예시 실행 여부 및 실행 방식 | checkpoint/설정 | 입력 → 출력 |
|---|---|---|---|
| AiZynthFinder | 실행. Python API tree search. 기본 USPTO+ZINC 결과와 사용자 지정 보강 template/stock 탐색 모두 저장됨 | 4.4.1, commit `21ff546d5f22331b078390a2f12dc04defc3f39c`; 파일에 별도 가중치 체크포인트 명시는 없음 | target SMILES + config → `aizynth_summary.json`, `aizynth_plain_summary.json`, `aizynth_route.json`, 보충 stock 근거 |
| SynthEx | 실행 안 함. README도 이 예시에서 하지 않았다고 명시 | submission commit `e4ff392ef0e9bdd58799922444901d6e76e5e6fd`; checkpoint 미기록 | 입력·출력 없음 |
| ASKCOS context_recommender | 실행. 2개 반응에서 `real_inference`; 로컬 서비스 POST `/api/v2/condition/FP` | v2 FP, 예시 commit `6c5155f5e09e94b2da0d9f29ba2cd0bb91fb72f4` | `{smiles,reagents,n_conditions}` JSON → 후보 성분, K 단위 온도, score (`askcos_raw.json`) |
| Parrot | 실행. CPU 설정으로 inference CLI, USPTO config. 실제 출력 CSV 존재 | 예시 commit `0fb2325567e21011589641544e32427c8244e2a9`; `outputs/Parrot_train_in_USPTO_Condition_enhance`, `configs/config_inference_use_uspto.yaml`; 온도 예측 안 함 | 반응 SMILES text → top-k 후보 CSV (`parrot_raw.csv`) |
| Yield-BERT (`rxn_yields`) | 실행. CPU 추론 및 in-domain held-out 대조 실행을 기록 | `trained_models/buchwald_hartwig/FullCV_01_split_2768/checkpoint-1730-epoch-10`; Buchwald–Hartwig 학습 | 성분 포함 반응 SMILES → 수율 백분율, 대조 결과 (`yieldbert_route_results.json`) |
| DRFP + random forest | 실행. DRFP 2048/radius 3/H-explicit 지문을 만들고 1000-tree RF; 훈련/검증 577, held-out 225 | 예시 패키지 버전 0.3.7; AstraZeneca ELN `data/az/az-2048-3-true.pkl.gz` | 반응 SMILES → 원시 수율 진단, held-out MAE/R² (`drfp_route_results.json`, `drfp_heldout_metrics.json`) |

두 수율 모델은 대상 경로 단계가 훈련 범위 바깥이라 예시에서도 원시 숫자는 남겼지만 `applicable_as_yield_prediction=false`로 기록했다. 보고 수율 적용 단계 수는 0이다. 예시에서 SynthEx 실행과 추가 분석(하네스 비교, MOPAC, EPI Suite, Discovery Studio Visualizer)은 하지 않았다.

## 예시 버전과 현재 clone 비교

| 모델 | 예시 버전/commit | 현재 저장소 checkout | 비교 |
|---|---|---|---|
| AiZynthFinder | 4.4.1 / `21ff546d5f22331b078390a2f12dc04defc3f39c` | master / 동일 commit | 동일 |
| SynthEx | submission / `e4ff392ef0e9bdd58799922444901d6e76e5e6fd` | submission / 동일 commit | 동일 |
| ASKCOS context_recommender | v2 FP / `6c5155f5e09e94b2da0d9f29ba2cd0bb91fb72f4` | main / `d3422bf7681d6dd62abec214ac2ddbb319d6031f` | 다름. 결과 재현용 커밋이 현재 shallow clone의 커밋에 없음. 이번 단계에서 추가 fetch 금지라 버전 전환 미실시 |
| Parrot | `0fb2325567e21011589641544e32427c8244e2a9` | master / 동일 commit | 동일 |
| rxn_yields | raw 기록에 저장소 commit 없음. checkpoint 상대경로만 있음 | master / `d9e6b87ce1b881978490d68bfc00021e3b48127a` | 예시 commit과 비교 불가 |
| DRFP | 0.3.7; commit 기록 없음 | main / `f3b713446a3c869d56d1f40ae4884e5ade796c83` | 예시 commit 미기록. 버전-commit 일치 여부는 현재 자료만으로 확정 못 함 |

## 현재 PC에 권장하는 격리 환경

모든 모델을 하나의 Python 환경에 섞지 말고 모델별 환경으로 분리한다. 이유: AiZynthFinder는 Python 3.10–3.12, SynthEx는 3.11 검증, Parrot 환경 파일은 Python 3.7 및 구형 Torch/Transformers, rxn_yields README는 Python 3.6을 요구하는 반면 예시 실행 기록은 Python 3.12.3/Torch 2.14.1 CPU/Transformers 5.21.0이다. 이는 예시의 수정된 실행 스택일 수 있고 공식 저장소 환경과 같다고 가정할 수 없다.

| 모델 | 권장 Python / 독립 환경 | OS·도구 계획 | CPU / 가중치·데이터·공식 위치 / 크기 | 키·비용·Windows 위험 |
|---|---|---|---|---|
| AiZynthFinder | 별도 Python 3.12 환경 우선 (공식 metadata 3.10–3.12) | Windows는 README가 Windows 10 테스트를 명시하지만 의존성별 호환 위험 때문에 WSL2 Ubuntu 환경을 우선 권장. Conda는 README 권장이나 현재 명령 미탐지. 일반 venv 대안은 사전 호환성 검토 필요 | CPU 경로 모델로 계획 가능. stock + expansion policy 필수, filter optional. 공식 README Figshare asset: https://figshare.com/articles/AiZynthFinder_a_fast_robust_and_flexible_open-source_software_for_retrosynthetic_planning/12334577 및 https://figshare.com/articles/dataset/A_quick_policy_to_filter_reactions_based_on_feasibility_in_AI-guided_retrosynthetic_planning/13280507. 용량 미확인. 저장소만으로 예시처럼 stock solved inference 불가 | API 키/유료 호출 필요성 미확인. Windows 빌드/RDKit, TensorFlow 등 optional backend 호환을 설치 전에 확인 |
| SynthEx | 별도 Python 3.11 + uv lock | Windows는 submission instructions상 미검증. WSL2 Ubuntu 권장; Conda 불필요, Docker는 필요하지 않음 | CPU 가능, GPU 불필요 명시. CPU offline demo 별도 simulated responses (모델 inference 아님). Gemini live API에 별도 키; AiZynthFinder stitching은 stock/policy 자산 별도. 환경 약 2 GB. Gemini 호출별 비용 불확실·사용량에 좌우 | Windows 미검증. 정확한 lock 재현 위해 Python 3.11 권장. API 호출은 비용이 발생할 수 있음; 요율은 실행 전 확인 |
| ASKCOS context_recommender | 컨테이너 내부 Python: pyproject에서 확인 후 고정; 별도 native Python 권하지 않음 | Docker Desktop + WSL2 Linux 컨테이너 권장. README는 CPU Docker/Singularity 절차만 문서화. Conda 불필요 | CPU 서비스 경로 있음. `scripts/download_trained_models.sh`가 v1/v2 모델을 Dropbox의 tar.gz에서 받음: `https://www.dropbox.com/scl/fi/97g21iqzxz4gw4l83xjye/v1.tar.gz?rlkey=orny64sno8kd3cbspgbs53qd0&dl=1`; `https://www.dropbox.com/scl/fi/9wft0zbxt6xhd3i3myvfo/v2.tar.gz?rlkey=1ltg6ie1vxc2ookeliotuliaq&dl=1`. 용량 미확인. README 추가 문서 파일에 model/weights README 존재 확인 필요 | 서비스 호출용 외부 API key/비용 언급 없음; 인터넷은 모델 asset 다운로드 시 필요. Linux shell/Docker가 요구되어 Windows PowerShell 직접 실행 부적합 |
| Parrot | 공식 env는 Python 3.7.15/PyTorch 1.13.1 CPU; 별도 환경 필수. Python 3.7은 현재 구형이라 legacy WSL2 환경 권장, Python 3.12로 임의 대체 금지 | README Linux 테스트. WSL2 Ubuntu + Conda/Mamba가 가장 문서와 가까움. CPU env 명시, CUDA 없음에도 CPU 추론 가능성 있음 | README의 Google Drive downloader는 5개 ZIP: dataset/USPTO, pretrain data, `Parrot_train_in_USPTO_Condition_enhance`, `best_rcm_model_pretrain`, `best_mlm_model_pretrain` (IDs README 참조). 총량 미확인. Parrot main checkpoint 필수, pretraining 파일은 inference에 어디까지 필요한지 코드/config 점검 후 선별 | API key 없음. Google Drive 다운로드 용량 및 경로 안정성 미확인. Python 3.7 wheel/최신 Windows 호환 위험 높음. Linux 경로·오래된 라이브러리로 WSL2 권장 |
| rxn_yields / Yield-BERT | 완전 분리 환경. upstream README는 Python 3.6 + RDKit 2020.03.3 + tmap; 예시가 실제 기록한 별도 실행은 Python 3.12.3, Torch 2.14.1+cpu, Transformers 5.21.0, rxnfp 0.0.7. 먼저 이 예시 스택의 저장소/API 패치와 재현 파일을 맞춰야 함 | WSL2 Linux 권장. Conda/Mamba가 구형 RDKit/tmap resolver에 유리. Native Windows는 metadata 지원 미확인 | CPU 실행은 예시에서 확인. 특정 checkpoint 현재 clone에 실체로 있음: `trained_models/buchwald_hartwig/FullCV_01_split_2768/checkpoint-1730-epoch-10`, 약 25.52 MB. 관련 데이터 `data/Buchwald-Hartwig/Dreher_and_Doyle_input_data.xlsx`가 저장소에 있음. 추가 weight download 불필요로 보이나 실행 환경 검증은 별도 | 외부 API 없음. 가장 큰 위험은 README 구형 환경과 예시 최신 실행환경의 차이, PyTorch/Transformers API 호환. 별도 lock/설치 지침 확보 전 설치 보류 |
| DRFP + RF | 별도 Python 3.12 환경 권장. 현재 프로젝트 Python 3.12.10은 예시 Python 3.12.3과 같은 minor. package 메타데이터 Python >=3.10 | 우선 native Windows CPU 환경으로 계획; Conda/Docker/WSL2 필수 아님. native 설치 전 RDKit/XGBoost wheel 확인 필요 | DRFP fingerprint 계산 자체에는 pretrained weights 불필요. 수율 RF는 예시에서 AstraZeneca ELN 데이터(훈련/검증 577)로 실행 시 학습; 해당 dataset은 현재 clone `data/az/az-2048-3-true.pkl.gz`에 이미 있음(약 2.06 MB). 사용 예시 기준 추가 다운로드 없음 | API key 없음. Windows classifier는 pyproject에 있으나 현재 PC에서 검증한 건 아님. RF 결과는 학습 범위·입력 구성과 일치할 때만 수율 해석 |

### 다운로드 예상량 판단

공식 소스가 가중치/ZIP의 크기를 제공하지 않는 경우 숫자를 추정하지 않고 미확인으로 둔다. 특히 AiZynthFinder Figshare assets, ASKCOS Dropbox tar.gz, Parrot Google Drive ZIP은 다음 단계에서 공식 목록의 파일 크기 확인 후 한 번에 필요한 파일만 받는다. SynthEx 환경은 instructions가 약 2 GB라고 적었고, rxn_yields checkpoint 및 DRFP dataset은 이미 clone 내부에 있다. 현재 C: 여유 약 125 GB지만 Docker 이미지, 캐시, 데이터 중복 공간은 각자 실제 크기를 확인한 뒤 예산화한다.

### 권장 설치 순서

1. 설치 전 파일/용량과 OS 상태 재점검. 필요 시 사용자 Windows 정책에 맞춰 WSL2 Ubuntu와 Docker Desktop을 준비한다(이번 단계에서는 실행하지 않음).
2. DRFP Python 3.12 CPU 환경: 외부 pretrained weight가 없어 가장 작은 독립 경로이며 Windows compatibility를 먼저 검증하기 쉬움.
3. AiZynthFinder Python 3.12 환경과 필요한 stock/expansion assets 선정. Asset 크기와 라이선스 범위를 확인한다.
4. rxn_yields 예시의 Python 3.12 실행 스택/코드 출처를 고정한 뒤 별도 환경으로 준비한다. upstream Python 3.6 설정을 그대로 현재 Python에 섞지 않는다.
5. SynthEx Python 3.11 + uv lock로 offline core와 Gemini live 경로를 분리한다. 유료 API key를 쓰기 전 모델/비용/호출 단계 확인.
6. ASKCOS CPU Docker 서비스와 공식 v1/v2 weight를 준비한다.
7. Parrot을 마지막으로 WSL2의 별도 Python 3.7 CPU legacy 환경에 구축한다. Drive asset 선택 및 크기를 확인하고 나서 받는다.
8. 각 환경을 하나씩 설치 후 모델별 최소 입력·출력을 smoke-check하고 버전/커밋/체크포인트·데이터 해시를 기록한다. 실제 다음 단계에서 사용자 지시 전까지 실행하지 않는다.

순서는 low-footprint/high-compatibility부터 legacy/container-heavy 단계로 진행하도록 제안한다. 이 계획 자체는 실행 승인이나 설치 완료를 뜻하지 않는다.

## 교수님 제공 코드와 추가 구현 코드

**ZIP에서 제공됨:** 후처리/검증 4개 스크립트. `collect_results.py`는 raw 결과를 `summary.json`과 CSV 표로 취합, `make_figures.py`는 경로·조건·Yield-BERT 그림 작성, `check_numbers.py`는 보고서 수치를 결과에서 검증, `md_to_docx.py`는 Markdown → DOCX 변환. `SKILL.md`는 절차/판정/보고서 규칙을 제공한다. 예시 보고서 및 예시 입력·raw 결과도 형식 자료로 제공됨.

**학생이 추가 구현해야 함:** 모델별 실행 래퍼 또는 재현 가능한 명령, 설정 파일, 입력/출력 정규화 어댑터. 구체적으로 AiZynthFinder Python API와 기본/보강 정책 탐색; ASKCOS 서버 시작·health check·HTTP POST; Parrot input text 생성 및 CPU inference; Yield-BERT checkpoint tokenizer/preprocessing/inference/역정규화; DRFP encoding + 고정 split 기반 RF training/evaluation; 버전/커밋/checkpoint/data hash와 실행 성공·실패를 기록하는 `model_versions.json`. SynthEx는 실행 선택 시 offline replay와 실제 Gemini 라이브 호출을 엄격히 구분하는 래퍼/비용·완료단계 기록이 필요하다. 재고/조건 후보 이름 정규화, 실패 로그, 사용자가 최종 검토하는 보고서 조립 코드도 구체화해야 한다.

예시 README는 실행 코드가 없다고 분명히 밝힌다. 그러므로 예시 raw outputs는 현재 checkout에서 다시 생성된 것이 아니며, 그대로 복사해 새 실행 결과로 표시하면 안 된다.

## 향후 GitHub 제출 구분

**포함해야 할 파일:** `README.md` 재현 안내, `skill/`의 SKILL.md 및 스크립트, 새로 작성하는 모델 실행/후처리 코드, 고정된 공개 설정/환경 lock 파일(키 제외), `model_versions.json`, provenance/실패 로그, 제출용 `results/<물질>/input.json`, raw JSON/CSV, 정리 JSON/CSV, `report/`의 그림(PNG/SVG), 최종 Markdown/PDF/DOCX 보고서, 라이선스·출처 및 재현 명령.

**제외할 파일:** `models/` 아래 여섯 외부 clone 전체(.git 포함), `.venv`/Conda 환경 및 패키지 캐시, 개인 `.env`·API keys/token, 사용 권한이 불분명한 외부 모델 가중치·체크포인트·원본 대용량 학습 데이터, 임시 다운로드 ZIP/tar, 중간 캐시와 실행 로그에 섞인 secret. 모델 사용이 필요하면 binary를 GitHub에 넣는 대신 공식 URL, 버전, SHA-256, 다운로드 명령을 문서화한다. 학습/배포 라이선스가 허용하면 별도 artifact storage를 검토한다.

현재 `.gitignore`의 `/models/*`는 외부 저장소 디렉터리 전체를 루트 Git에서 제외한다. `results/`, `report/`, `skill/`을 제외하는 규칙은 없다. 단, `*.pkl`·`*.bin`·`*.zip` 같은 전역 확장자 규칙은 해당 확장자를 쓰는 제출 결과/증거도 제외하므로 주의한다. 최종 필수 산출물은 JSON/CSV/MD/PNG/PDF/DOCX를 사용하고, `results`나 `report` 아래에 필요한 `.pkl` 또는 `.bin`을 만들지 않는 편이 안전하다. 프로젝트 루트는 현재 Git repo가 아니므로 향후 repo 초기화/추가 시 `git check-ignore -v`와 `git status`로 실제 포함 여부 검증이 필요하다.

## 이번 단계 제한 준수

ZIP 원본은 수정하지 않았고, ZIP을 읽어 별도 `reference/` 아래 압축 해제했다. 패키지 설치, 추가 가중치 다운로드, 모델 실행, 약물 선정, 최종 제출 보고서 작성은 하지 않았다. 이번에 작성한 문서는 분석/설치 계획 문서이며 제출용 화학 보고서가 아니다.

## 참고 근거

- ZIP 내부 README.md, SKILL.md, `results/propranolol/raw/model_versions.json`, 모든 모델 원본 결과 및 4개 스크립트.
- 현재 각 모델 checkout의 README, pyproject/environment/Docker 설정 및 현재 git checkout.
- Docker Desktop 공식 Windows/WSL2 문서: https://docs.docker.com/desktop/setup/install/windows-install/ , https://docs.docker.com/desktop/features/wsl/
- uv 공식 Python 지원/설치 문서: https://docs.astral.sh/uv/reference/policies/python/ , https://docs.astral.sh/uv/getting-started/installation/
