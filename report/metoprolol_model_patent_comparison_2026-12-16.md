# Metoprolol 경로·조건 및 특허 수율 비교

작성: 2026-12-16. 대상은 최종 확정되지 않은 비교 사례다. 입력 물질은 Metoprolol이며 특허 공정은 문헌 근거다.

## 실제 실행 상태

- ASKCOS context recommender: 기존 Docker 이미지와 로컬 가중치로 두 반응의 CPU API 추론을 각각 완료(HTTP 성공, 각 응답 10개). 원본 JSON과 상태/로그는 `results/model_smoke_tests/askcos/` 및 `logs/`에 있다.
- Parrot: 별도 Linux CPU 실행에서 두 반응의 top-k 조건을 얻었다. 입력·환경·상태는 `results/candidate_screening/`에 기록되어 있다.
- 추천 점수는 각 모델 내부 순위 점수이며 확률/수율이 아니다. 서로 다른 모델 점수끼리 크기를 비교하지 않는다.
- ASKCOS 응답 온도 단위와 조성량 단위는 저장소 API 응답에서 확인되지 않아 원시 숫자로만 보존한다.
- 이번 Parrot 조건 설정은 temperature prediction을 비활성화했으므로 온도값이 없다. 이를 누락이나 0으로 읽지 않는다.

## 비교

| 단계 | ASKCOS top-1 | Parrot top-1 | 특허 문헌 |
|---|---|---|---|
| step2_o_alkylation | agents `O; O[Na]`, raw T `323.39534200429915`, rank `0.05561642164062532` | solvent `O`, reagent `[Na+].[OH-]`, rank `-1.224` | US6252113B1: epichlorohydrin, aqueous 50% NaOH; ~50→60 °C; intermediate yield 80% theory, 98% GC purity |
| step3_epoxide_opening | agents `(no additional agent)`, raw T `347.13888131976125`, rank `0.2741698920726776` | solvent `CC(C)O`, reagent ``, rank `-1.2225` | US6252113B1: isopropylamine in isopropanol, reflux 2–5 h; metoprolol base ~95% theory, 96% purity |

ASKCOS step 2의 물/NaOH 추천은 특허의 수성 NaOH 환경과 질적으로 부합한다. Parrot은 물과 수산화나트륨을 반환한다. ASKCOS step 3은 추가 agent가 없는 조건을 1위로 반환했지만, Parrot은 isopropanol을 top solvent로 반환해 US6252113B1의 isopropanol reflux 사례와 질적으로 부합한다. 모델은 온도·시간·투입량 전체를 문헌 공정 그대로 재현한 것이 아니다.

## 특허 실험 수율의 범위

US6252113B1은 glycidyl ether 중간체를 이론 수율 약 80%, GC 순도 98%로 보고하며, 후속 isopropylamine 개환의 metoprolol base를 이론 수율 약 95%, 순도 96%로 보고한다. 이 값은 해당 특허의 실험 보고값이고 ASKCOS/Parrot/Yield-BERT/DRFP 예측이 아니다. 다른 특허 US20090247642A1의 67.15%는 metoprolol succinate 전체 공정 산출량이며 개별 두 단계 수율로 치환하지 않는다.

## 반응식과 MOPAC 그림

![두 단계 모델 비교 경로](../results/candidate_screening/figures/metoprolol_two_step_route.png)

![MOPAC PM7 descriptor](../results/candidate_screening/figures/mopac_pm7_descriptors.png)

MOPAC는 다섯 중성 분자의 기체상 PM7 geometry/descriptors를 최적화한 계산이다. 그림의 orbital energy와 dipole은 route feasibility, reaction barrier, BP/MP, 수율을 뜻하지 않는다. 서로 다른 분자 조성의 heat of formation을 직접 빼서 반응 에너지로 만들지 않았다.

## 재현 파일

- 비교 데이터: `results/candidate_screening/metoprolol_model_patent_condition_comparison.csv`
- ASKCOS 원본 응답: 비교 CSV의 `askcos_source` 참조
- 입력: `skill/synthesis-report/inputs/askcos_metoprolol_step2_fp.json`, `askcos_metoprolol_step3_fp.json`
- 생성 스크립트: `skill/synthesis-report/scripts/build_metoprolol_evidence.py`
- 특허: [US6252113B1](https://patents.google.com/patent/US6252113B1/en), [US20090247642A1](https://patents.google.com/patent/US20090247642A1/en)
