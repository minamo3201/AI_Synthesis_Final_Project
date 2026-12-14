# AI 신약 유기합성학 기말 프로젝트: 저장소 조사 결과

기준: clone된 README, pyproject 및 환경 파일을 읽어 확인. 실행/설치 검증은 수행하지 않음. “미확인”은 제공 자료에서 명시 근거를 찾지 못했다는 뜻.

| 저장소 | 결과 / 역할 | 요구사항 | 가중치 | CPU/GPU | Windows | API/비용 | URL · 브랜치 · 커밋 |
|---|---|---|---|---|---|---|---|
| AiZynthFinder | 성공. MCTS 기반 역합성 계획 및 template expansion | Python >=3.10,<3.13, Conda 권장. pyproject에는 pandas, RDKit, ONNX Runtime 등. | expansion policy와 stock 필수, filter policy 선택 사항. 별도 public data 내려받기 문서화 | CPU/GPU 요구 미확인 | README에서 Windows 10 테스트 명시 | 외부 API/요금 미확인 | https://github.com/MolecularAI/aizynthfinder · master · 21ff546d5f22331b078390a2f12dc04defc3f39c |
| SynthEx | 성공(submission). LLM agent 기반 전략 역합성/경로 생성, 선택적 AiZynthFinder stitching | Python 3.11 권장(메타데이터상 3.11/3.12), uv lock. RDKit 2023.9.6, Pydantic 2.13.4, PyYAML 6.0.3. manuscript extra: Google Gen AI SDK, AiZynthFinder | 온라인 stitching에는 별도 stock/policy assets 필요. offline demo는 시뮬레이션 데이터 | GPU 불필요 명시; laptop CPU offline demo 지원 | 제출판에서 Windows 미검증 명시 | 라이브 planning은 Gemini API key와 인터넷 필요. 사용량 기반 비용 여부/요율 미확인 | https://github.com/schwallergroup/synthex · submission · e4ff392ef0e9bdd58799922444901d6e76e5e6fd |
| ASKCOS context_recommender | 성공. 반응 조건 추천 서비스 (v1/v2) | README는 Docker/Singularity 중심. Python/package 버전은 pyproject/setup.cfg 조사 필요하나 정확 버전 미확인 | README에 trained models 별도 다운로드 절차 명시 | CPU Docker/Singularity 경로 명시 | Windows 직접 실행은 미확인(컨테이너 경로 문서화) | API key/비용 미확인. 로컬 HTTP 서비스 사용 예 | https://gitlab.com/mlpds_mit/askcosv2/context_recommender · main · d3422bf7681d6dd62abec214ac2ddbb319d6031f |
| Parrot | 성공. 반응 조건(촉매/용매/시약/온도) 예측 | README: Python >=3.7, PyTorch >=1.10, RDKit >=2019, Transformers 4.18.0, SimpleTransformers 0.63.6. envs_cpu.yaml은 Linux용 Python 3.7.15/PyTorch 1.13.1 CPU | 사전학습/조건 모델 및 데이터 ZIP 다운로드 필요 | README inference에서 CPU `--gpu -1` 지원, GPU도 지원 | 저장소는 Linux에서 테스트; Windows 미확인 | API key/비용 미확인 | https://github.com/wangxr0526/Parrot · master · 0fb2325567e21011589641544e32427c8244e2a9 |
| rxn_yields | 성공. 반응 SMILES로 수율 회귀 예측 (Yield-BERT) | README: Python 3.6, RDKit 2020.03.3.0, tmap; `pip install -e .`. 구형 환경이며 추가 requirements 확인 필요 | 저장소에 `trained_models/`가 포함된 것을 확인. 실행에 필요한 정확한 checkpoint 선택/다운로드 여부 미확인 | CPU/GPU 명시 미확인 | 미확인 | API key/비용 미확인 | https://github.com/rxn4chemistry/rxn_yields · master · d9e6b87ce1b881978490d68bfc00021e3b48127a |
| drfp | 성공. 반응 fingerprint 인코딩; 수율/반응 분류 등 다운스트림 ML 특성 | Python >=3.10; `tqdm`, `click`, `xgboost`, `openpyxl`, `numpy>=2.2.2`, `rdkit>=2024.9.4`, `pre-commit>=4.1.0` | fingerprint 라이브러리 자체에는 가중치 필수 여부 미확인. README 예제의 수율 예측은 별도 학습 모델 | CPU/GPU 정보 미확인 | pyproject에 Windows 분류자 포함(실행 검증은 미확인) | 외부 API/비용 미확인 | https://github.com/reymond-group/drfp · main · f3b713446a3c869d56d1f40ae4884e5ade796c83 |

## 시스템 사양

- Windows (현재 프로젝트 경로 기준)
- Python 3.12.10
- Conda 명령: PATH에서 찾지 못함
- Git 2.56.1.windows.1
- RAM 15.69 GB
- GPU: Intel Iris Xe 통합 그래픽, 보고된 전용/공유 메모리 표시는 2 GB. CUDA/NVIDIA GPU 확인 안 됨
- C: 총 216.07 GB, 사용 가능 125.52 GB (측정 시점)

## 유의점

- 저장소 README의 지원 OS는 현재 PC에서 실제 실행한 결과가 아님.
- rxn_yields README에는 `trained_models/`가 있으나 프로젝트 `.gitignore`에서 그 확장자들을 무시하도록 설정했다. Git 관리 대상인지 `git ls-files`로 확인한 결과 저장소 tracked 파일로 파악됨. 부모 프로젝트에서 중첩 저장소 디렉터리 전체를 무시한다.
