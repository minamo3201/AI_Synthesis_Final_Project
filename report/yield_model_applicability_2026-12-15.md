# 수율 모델 적용 가능성 검토

작성일: 2026-12-15. **후보별 수율 예측은 실행하지 않았다.** 현재 검증된 checkpoint와 데이터가 대상 반응을 대표하지 않는다고 판단했기 때문이다.

## DRFP + AZ 데이터 회귀기

DRFP는 반응 SMILES에서 데이터 의존적 학습 없이 fingerprint를 만드는 표현 방식이다. 수율을 출력하는 회귀기는 별도 학습 데이터가 필요하다. 이 프로젝트의 재현 실험은 공식 AZ 데이터셋에서 학습한 1,000-tree Random Forest다.

공식 AZ source CSV에는 750개 반응이 있다. RDKit 구조 SMARTS로 확인했을 때 742개에 아릴 할라이드 반응물, 706개에 N–H 아민 반응물, 719개 생성물에 아릴 C–N 결합 패턴이 있었다. 이 세 구조 패턴을 모두 만족한 행은 706/750 (94.1%)이다. 이는 **반응명 분류 결과가 아니라 구조 패턴 기반 근사 검사**이지만, 가용 AZ 학습 자료가 아릴 아민화/C–N coupling 계열에 강하게 치우쳤음을 보여준다.

| 프로젝트 반응 | 구조 패턴 결과 | 적용 판정 |
|---|---|---|
| Lidocaine 마지막 단계 | 반응물 아릴 할라이드 없음; 생성물에 새 아릴 C–N 패턴 없음. 방향족 고리는 유지되고 chloroacetamide의 지방족 염소 위치에서 치환하는 반응 | AZ benchmark의 주된 aryl-halide amination 패턴과 다름. 수율 출력 부적용 |
| Metoprolol 단계 2 | epichlorohydrin과 phenol의 O-alkylation; 아릴 할라이드 또는 아릴 C–N 생성물 패턴 없음 | 수율 출력 부적용 |
| Metoprolol 단계 3 | glycidyl epoxide의 isopropylamine 개환; aryl C–N 결합 형성 없음 | 수율 출력 부적용 |

추가로 공식 인코딩 스크립트는 반응 입력을 `reactant_smiles + solvent_smiles + base_smiles >> product_smiles`로 구성한다. 후보 예측에서 사용할 Parrot 용매/시약은 모델 추정치이고 실험 확인값이 아니다. 이 조합으로 예측을 강행하면 미검증 조건을 수율 모델 입력으로 재사용하게 된다.

기존 AZ split 0 벤치마크의 MAE 20.804731 percentage points, R² 0.231522는 별도 held-out 평가다. 그 재현 runner는 525개 train 배열에서 뽑은 52개 validation 행을 다시 train에 합쳐 총 577행으로 fit했다. 따라서 unique training rows는 525이며 validation 52행은 독립 검증셋이 아니다. Test 225행은 별도로 유지된다. 이 벤치마크 수치를 후보 반응의 오차 한계로 해석하지 않는다.

## Yield-BERT

실제로 설치·평가된 checkpoint는 Dreher–Doyle **Buchwald–Hartwig HTE `FullCV_01_split_2768`** 모델이다. 이 프로젝트의 공식 held-out 재현 결과는 train 2,767행, test 1,188행, MAE 4.209542 percentage points, R² 0.948237이다. 이는 해당 HTE 분할 안의 성능이다.

세 후보 반응은 각각 지방족 SN2 아민화, 페놀 O-alkylation, epoxide 개환이다. 아릴 할라이드와 아민의 Buchwald–Hartwig C–N cross-coupling 대상이 아니므로 Yield-BERT의 해당 checkpoint로 수율을 산출하지 않았다. Held-out MAE를 이 반응들에 이전하지 않는다.

## 결론 및 재현 정보

현재 자료로는 두 모델 모두에서 **보고 가능한 후보별 수율이 없다**. 이는 실행 실패가 아니라 범위 부적합을 이유로 한 의도적 미실행이다. DRFP가 반응 문자열을 encode할 수 있다는 사실만으로 회귀 출력이 보정되거나 유효해지지 않는다.

- 재현 스크립트: `skill/synthesis-report/scripts/assess_yield_model_scope.py`
- 집계 결과와 데이터 해시: `results/yield_model_scope_assessment.json`
- DRFP benchmark 결과: `results/drfp_reference_dataset/heldout_metrics.json`
- Yield-BERT benchmark 결과: `results/yieldbert_reference_dataset/heldout_metrics.json`
- 공식 출처: [DRFP](https://github.com/reymond-group/drfp), [rxn_yields](https://github.com/rxn4chemistry/rxn_yields)
- 개별 반응 유사도 기반 적용 경계나 calibration threshold는 검증되지 않았으므로 임의의 cut-off를 설정하지 않았다.
