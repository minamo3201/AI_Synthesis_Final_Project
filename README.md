# AI 신약 유기합성학 기말 프로젝트

## 목적

유기합성 경로, 반응 조건, 수율 예측을 공개 AI 모델로 재현하고, 모델별 적용 범위와 한계를 구분해 제출 가능한 결과물과 재현 지침을 만든다. 각 단계의 원본 출력과 버전을 보존하고, 보고서 수치는 추적 가능한 결과 파일에 근거한다.

## 교수님 요구사항 및 제출 형태

- 대상 물질의 선택 이유와 구조를 기록한다.
- 합성 경로와 단계별 반응을 검토하고, 조건 예측과 수율 결과를 적용 가능성에 따라 해석한다.
- 사용한 모델, 저장소 버전/커밋, 설정, 가중치, 실행 여부를 기록한다. 실행하지 않은 모델은 이유를 적는다.
- 제출물에는 Skill, 실행 코드, 원본 및 정리 결과, 표와 그림, 최종 보고서, 재현 절차를 포함한다.
- 모델 점수는 수율로 취급하지 않는다. 수율 모델의 학습 범위와 입력 조건이 맞지 않으면 숫자를 보고 수율로 쓰지 않는다.
- 상세 절차와 판정 규칙은 [synthesis-report Skill](skill/synthesis-report/SKILL.md)을 따른다.

## 공식 모델 저장소와 현재 checkout

| 역할 | 모델 | 공식 저장소 | 현재 브랜치 / 커밋 |
|---|---|---|---|
| 합성 경로 | AiZynthFinder | https://github.com/MolecularAI/aizynthfinder | `master` / `21ff546d5f22331b078390a2f12dc04defc3f39c` (README 버전 4.4.1) |
| 합성 경로 | SynthEx | https://github.com/schwallergroup/synthex/tree/submission | `submission` / `e4ff392ef0e9bdd58799922444901d6e76e5e6fd` |
| 합성 조건 | ASKCOS context_recommender | https://gitlab.com/mlpds_mit/askcosv2/context_recommender | `main` / `d3422bf7681d6dd62abec214ac2ddbb319d6031f` |
| 합성 조건 | Parrot | https://github.com/wangxr0526/Parrot | `master` / `0fb2325567e21011589641544e32427c8244e2a9` |
| 수율 | Yield-BERT (`rxn_yields`) | https://github.com/rxn4chemistry/rxn_yields | `master` / `d9e6b87ce1b881978490d68bfc00021e3b48127a` |
| 수율 표현 | DRFP | https://github.com/reymond-group/drfp | `main` / `f3b713446a3c869d56d1f40ae4884e5ade796c83` (예시에서 기록한 패키지 버전 0.3.7) |

커밋은 현재 shallow clone에서 확인한 값이다. ASKCOS 예시 결과는 다른 커밋(`6c5155f5e09e94b2da0d9f29ba2cd0bb91fb72f4`)을 기록하고 있어 결과 재현 시 버전을 별도로 맞춰야 한다. 모델 버전·설치 요구사항 세부 내용은 `report/`의 계획 문서를 참고한다.

## 현재 진행 상황

- 여섯 공식 저장소를 `models/`에 shallow clone하고 현재 커밋을 기록했다.
- `git fsck`에서 로컬 객체 검사 오류를 발견하지 못했다. 단, 이는 전체 원격 이력이 아니라 내려받은 shallow 객체 범위에 대한 확인이다.
- 교수님 예시 ZIP을 분석했다. 예시는 일부 모델의 과거 출력과 후처리 코드/보고서 형식을 제공하지만 모델 실행 코드는 포함하지 않는다.
- DRFP와 Yield-BERT는 공식 held-out 데이터로 CPU 벤치마크를 실행했고, 저장된 예측 행에서 MAE를 재검산했다. AiZynthFinder는 비약물 smoke route 이후 propranolol, lidocaine, metoprolol 후보를 순차 CPU 검색했다. 세 후보 모두 해결 경로를 반환했지만 반응 분류가 `Unrecognized`여서 화학 검토가 필요하며, 이를 최종 물질 선정으로 간주하지 않는다. Parrot 공개 데이터·체크포인트는 확보했지만 WSL2가 준비되지 않아 미실행이다. ASKCOS 공식 가중치는 SHA-256/tar 검증 후 추출했지만 컨테이너와 추론은 WSL2/Linux Docker Engine 대기 상태다. Windows 11 Home은 Docker Desktop의 현재 공식 지원 에디션 목록에 없어 Ubuntu WSL 안의 Docker Engine을 우선 검토한다. SynthEx CLI의 schema/chemistry 검증과 schema export는 성공했으며, 오프라인 데모는 Windows 체크포인트 해시 오류로 실패했다. 원인은 공식 소스의 digest 검사와 Windows 텍스트 개행 저장 차이로 추적했으며, 소스를 수정하거나 검증을 우회하지 않았다. 최종 대상 물질 선정과 보고서는 아직 진행하지 않았다.
- 예시의 실제 실행 여부, 버전 차이 및 PC 환경에 맞춘 설치 계획: [교수님 예시 분석 및 환경 계획](report/example_analysis_and_environment_plan.md).
- 현재 저장소 조사: [모델 저장소 환경 목록](report/repository_environment_inventory.md).

## 재현 계획

1. 결과를 저장할 대상을 정한 뒤 이름·SMILES를 검증하고 `results/<name>/input.json`에 기록한다.
2. 모델별 독립 환경을 준비하고 Python, 패키지, 저장소 커밋, checkpoint/data 해시를 고정한다.
3. 합성 경로, 반응 조건, 수율 모델을 각각 실행해 변경하지 않은 원본 결과를 `results/<name>/raw/`에 저장한다. 오류·미실행 사유도 기록한다.
4. 예시 후처리 스크립트로 요약/표와 그림을 만들고, 수치 근거 검사를 수행한다.
5. raw 결과와 적용 가능성 판정을 근거로 최종 보고서와 재현 명령을 작성한다.
6. 제출 전 `git status`, ignore 검사, 파일 크기 및 민감정보 검사를 수행한다.

## 디렉터리 원칙

- `models/`: 외부 clone과 모델 자산. Git 업로드 제외.
- `reference/`: 교수님 제공 예시. 원본 및 압축 해제본은 Git 업로드 제외.
- `skill/`, `results/`, `report/`, `logs/`: 재현 가능한 제출물과 작업 기록으로 추적 대상.
- 가상환경, 비밀 키, credential, 대용량 체크포인트와 학습 데이터는 저장소에 넣지 않는다. 필요한 모델 자산은 공식 경로와 해시를 문서화한다.

## 실행 업데이트 (2026-12-14)

- DRFP: 공식 AZ split 0 held-out 벤치마크에서 MAE 20.804731 percentage points, R² 0.231522. 결과는 `results/drfp_reference_dataset/`에 있다.
- Yield-BERT: 공식 Buchwald–Hartwig `FullCV_01` 분할에서 2,767 train / 1,188 held-out, MAE 4.209542 percentage points, R² 0.948237. 저장 체크포인트의 평가 R² 0.948535와 대조했으며, 상세 결과는 `results/yieldbert_reference_dataset/`에 있다. 이 평가는 HTE 벤치마크이지 특정 약물 경로의 수율 예측이 아니다.
- AiZynthFinder 4.4.1 Python 3.12 CPU 환경 설치 완료. CLI 시작 오류로 발견된 PyArrow/NumPy 충돌은 PyArrow 19.0.1로 해결했다. 공개 정책, 템플릿, ZINC 재고 파일 다운로드와 체크섬 검증을 마쳤고, 비약물 smoke input으로 라우트 실행을 확인했다.
- Parrot 공개 학습자료와 체크포인트 다섯 파일을 공식 링크에서 내려받고 ZIP CRC를 검사했다. ASKCOS v1/v2 공식 CPU 모델 파일도 각각 약 137 MiB/2.08 GiB로 다운로드해 SHA-256 및 tar 무결성 검사를 마치고 무시 대상 모델 경로에 추출했다. ASKCOS와 Parrot 실행은 WSL2/Docker 시스템 준비 관문을 기다린다.
- 세부 명령, 해시, 환경, 오류 및 해결 과정은 `logs/`에 기록한다. 다운로드된 모델/데이터와 설치 파일은 Git에서 제외된다.
- 후보 비교의 입력, 실제 AiZynthFinder 원본 출력, 요약 CSV/JSON, 구조 그림 및 해석은 `results/candidate_screening/`과 `report/candidate_screening_2026-12-15.md`에 기록한다. 이 결과만으로 최종 약물을 확정하지 않는다.
- ASKCOS 및 Parrot용 Linux CPU 실행 wrapper와 timeout·자원 감시 절차를 준비했으나 아직 WSL 설치 전이라 실행하지 않았다. 후보 route에서 만든 조건 모델 입력 5건도 chemistry review 전용으로 표시했으며, ASKCOS/Parrot에는 아직 제출하지 않았다.
- ASKCOS 설치 및 가중치 용량 조사, SynthEx 오프라인 데모 실패 및 해결 시도는 `logs/`에 기록했다. 현재 Solar Pro 4는 호출하지 않는다.
