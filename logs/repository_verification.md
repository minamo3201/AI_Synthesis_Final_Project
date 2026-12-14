# 외부 모델 저장소 다운로드 검증 로그

일시: 2026-12-04 (시스템 로컬 날짜)
범위: 읽기 전용 조사. 추가 fetch/clone/download, 패키지 설치, 모델 실행 없음.

## 명령 및 기준

- 각 저장소에 `git remote -v`, `git branch --show-current`, `git rev-parse HEAD`, `git rev-parse --is-shallow-repository`, sparse/partial clone 설정 조회, `git fsck --full --no-reflogs`, `git lfs ls-files` 수행.
- PowerShell `Get-ChildItem -Recurse -File -Force` 및 파일 길이 합산으로 작업 트리 전체 파일 수/크기 산출. `.git` 메타데이터도 포함. MB는 1,048,576 bytes 기준.
- README 및 소스/설정 존재 여부 확인.

## 결과

| 저장소 | remote URL | 브랜치 / 커밋 | fsck | 파일 / MB | README · 소스 · 설정 | shallow / sparse / partial | LFS |
|---|---|---|---|---:|---|---|---|
| aizynthfinder | https://github.com/MolecularAI/aizynthfinder | master / 21ff546d5f22331b078390a2f12dc04defc3f39c | 오류 출력 없음 | 206 / 3.40 | 있음 · 있음 · env-dev.yml, pyproject.toml | shallow=true / sparse 미설정 / promisor 및 filter 미설정 | 0 tracked LFS files; 포인터 후보 없음 |
| synthex | https://github.com/schwallergroup/synthex | submission / e4ff392ef0e9bdd58799922444901d6e76e5e6fd | 오류 출력 없음 | 144 / 4.41 | 있음 · 있음 · Dockerfile, instructions.md, pyproject.toml | shallow=true / sparse 미설정 / promisor 및 filter 미설정 | 0; 포인터 후보 없음 |
| context_recommender | https://gitlab.com/mlpds_mit/askcosv2/context_recommender | main / d3422bf7681d6dd62abec214ac2ddbb319d6031f | 오류 출력 없음 | 78 / 0.20 | 있음 · 있음 · Dockerfile, pyproject.toml, setup.cfg | shallow=true / sparse 미설정 / promisor 및 filter 미설정 | 0; 포인터 후보 없음 |
| Parrot | https://github.com/wangxr0526/Parrot | master / 0fb2325567e21011589641544e32427c8244e2a9 | 오류 출력 없음 | 649 / 128.74 | 있음 · 있음 · envs.yaml, envs_cpu.yaml | shallow=true / sparse 미설정 / promisor 및 filter 미설정 | 0; 포인터 후보 없음 |
| rxn_yields | https://github.com/rxn4chemistry/rxn_yields | master / d9e6b87ce1b881978490d68bfc00021e3b48127a | 오류 출력 없음 | 470 / 1619.26 | 있음 · 있음 · setup.py | shallow=true / sparse 미설정 / promisor 및 filter 미설정 | 0; 포인터 후보 없음 |
| drfp | https://github.com/reymond-group/drfp | main / f3b713446a3c869d56d1f40ae4884e5ade796c83 | 오류 출력 없음 | 113 / 549.82 | 있음 · 있음 · pyproject.toml | shallow=true / sparse 미설정 / promisor 및 filter 미설정 | 0; 포인터 후보 없음 |

`git fsck` 각 실행은 종료 후 별도 dangling/unreachable/broken 메시지를 내지 않았음. shallow 저장소이므로 확인 범위는 로컬에 내려온 커밋/객체이며, 전체 원격 이력의 무결성을 입증하지는 않음. LFS tracked 목록은 모두 비었고, 작은 파일의 LFS pointer 헤더 검색에서도 포인터를 찾지 못함. 실제 non-LFS weights는 포인터가 아님.

## 학습 데이터 / 가중치 판단

- AiZynthFinder: 코드 저장소는 정상. README에 expansion policy 및 stock 파일을 별도 Figshare 또는 `download_public_data`로 받도록 명시. 해당 별도 asset은 현재 프로젝트에서 받지 않음. 모델 planning 불가.
- SynthEx: 코드와 offline replay demo 포함. submission instructions는 Gemini key를 요구하며 AiZynthFinder stitching에는 별도 stock/policy assets 필요. API key/assets 미제공이므로 라이브 end-to-end 실행 불가; 단 코드에 명시된 offline demo 데이터는 있음(이번에는 실행 안 함).
- context_recommender: README가 `scripts/download_trained_models.sh`로 trained models를 별도 받도록 명시. weights 다운로드 전이며 서비스 추론 불가.
- Parrot: README가 Google Drive에서 dataset/pretrain data 및 condition/pretrain checkpoints ZIP을 별도 다운로드하도록 명시. 체크포인트/데이터가 준비되지 않아 README 절차 기준 추론 불가. clone 용량은 128.74 MB.
- rxn_yields: 저장소에 `trained_models/`가 포함되고 확인한 checkpoint 파일들은 실체 파일(총 288개, 약 816.59 MB)이며 LFS 포인터 아님. 저장소 자료 기준 학습된 모델 파일은 내려와 있음. 다만 과거 의존성 환경(Python 3.6/RDKit 2020.03.3/tmap)이고 현재 설치/실행 검증을 안 했으므로 실제 실행 가능은 미확인.
- drfp: fingerprint 코드/패키지 정상. DRFP fingerprint 생성은 코드만으로 가능한 성격이나 예제 yield-prediction은 별도 학습된 downstream 모델/학습이 필요할 수 있음. 해당 저장소에서 바로 실행할 downstream 모델 bundle의 준비 상태는 미확인.

모든 경우 “다운로드 상태: 저장소 코드/현재 clone checkout 존재”와 “실제 모델 실행 상태”를 별도 판단. 실행 상태는 설치/검증을 하지 않았으므로 rxn_yields 이외에도 성공이라고 단정하지 않음.

## .gitignore 확인

- 현재 루트에는 `.git`이 없어 `git check-ignore` 실제 판정 명령은 `fatal: not a git repository`로 수행 불가.
- 규칙 텍스트를 확인: `results/` 및 `report/` 패턴 없음. 따라서 예측 결과, 그림, 최종 보고서는 명시적으로 제외되지 않음.
- `models/*`만 루트 기준 외부 clone 전체를 무시하고 `.gitkeep` 예외가 있음. `runs/`, `outputs/`, `dataset/`은 이름에 무관하게 해당 디렉터리명인 경우 무시.
- 확장자 단위 규칙에는 `*.pkl`, `*.bin`, `*.zip` 등이 포함됨. 최종 보고서가 이 확장자들을 쓰지 않는다면 해당되지 않음. 보고서 그림 형식 PNG/PDF/JPG는 무시 규칙 없음.
- 루트 Git 저장소 초기화 이후에 `git check-ignore -v`로 재검증 권고. 루트에 Git을 초기화하지 않았고, 이번 검증을 위해 초기화하지 않음.

## 실행 이력 및 제한

- 첫 검사 배치에 포함된 `rxn_yields` 전체 fsck/재귀 순회는 30초 실행 제한에서 끝나지 않아 시간 초과됨. 이후 개별 fsck와 순회를 별도 실행했고 결과 확보.
- 최초 PowerShell clone 배치 이력 및 다운로드 지연은 기존 `setup.log.md` 참조.
- 모델/패키지 설치, 가중치 추가 다운로드, 예측/데모 실행, 과학적 판단은 수행하지 않음.
