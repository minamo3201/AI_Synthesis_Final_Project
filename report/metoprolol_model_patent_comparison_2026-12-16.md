# Metoprolol 경로·조건 및 특허 수율 비교

작성: 2026-12-16. 최종 분석 대상은 사용자가 확정한 Metoprolol free base이며 stereochemistry는 입력에서 unspecified다. 특허 공정은 문헌 근거다.

## 실제 실행 상태

- AiZynthFinder 4.4.1 CPU 검색은 4개 후보 경로를 반환했고 상위 경로는 3단계, precursor 4/4 stock 표시, search score 0.98655였다. 반응 분류 표시는 Unrecognized다. search score는 수율·확률이 아니며 stock 표시는 구매 가능성 보증이 아니다.
- ASKCOS context recommender: 기존 Docker 이미지와 로컬 가중치로 두 반응의 CPU API 추론을 각각 완료(HTTP 성공, 각 응답 10개). 원본 JSON과 상태/로그는 `results/model_smoke_tests/askcos/` 및 `logs/`에 있다.
- Parrot: 별도 Linux CPU 실행에서 두 반응의 top-k 조건을 얻었다. 입력·환경·상태는 `results/candidate_screening/`에 기록되어 있다.
- SynthEx live Metoprolol inference was not run. The official offline demo is simulated; its output is not treated as target inference. The configured Gemini 3.1 Pro Preview API model has no free tier and requires an account credential.
- Yield-BERT and target-specific DRFP yield predictions were not run because the available checkpoint/data scope does not support these route reactions. Separate held-out benchmarks are reported only as benchmarks.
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

US6252113B1 working example: p-(2-methoxyethyl)phenol and epichlorohydrin (~1.45 eq) in water are heated to ~50°C; 50% NaOH (~1.4 eq) is added over 3 h as the mixture rises to ~60°C, then stirred 1 h. Reduced-pressure distillation gives the glycidyl ether at 80% theoretical yield and 98% GC purity. Step 2 combines the epoxide with isopropanol and isopropylamine (3–6 eq), refluxes 2–5 h, and reports metoprolol base at ~95% theoretical yield and 96% purity. These are patent experimental values, not model predictions. Do not convert a succinate-process overall yield from another patent into a step yield.

## 반응식과 MOPAC 그림

![두 단계 모델 비교 경로](../results/candidate_screening/figures/metoprolol_two_step_route.png)

![MOPAC PM7 descriptor](../results/candidate_screening/figures/mopac_pm7_descriptors.png)

![MOPAC PM7 3D geometry](../results/metoprolol/figures/metoprolol_mopac_pm7_3d.png)

MOPAC는 다섯 중성 분자의 기체상 PM7 geometry/descriptors를 최적화한 계산이다. 그림의 orbital energy와 dipole은 route feasibility, reaction barrier, BP/MP, 수율을 뜻하지 않는다. 서로 다른 분자 조성의 heat of formation을 직접 빼서 반응 에너지로 만들지 않았다.

## EPI Suite 물성 추정

EPI Suite web beta API의 실제 MPBPWIN v1.44 계산(HTTP 200)은 neutral free-base 입력에 대해 selected estimated MP 116.15°C (Joback 152.53°C; Gold/Ogle 97.97°C; arithmetic mean 125.25°C), selected BP 362.44°C, selected vapor pressure at 25°C 2.877e-7 mmHg를 반환했다. 추정 MP가 25°C보다 높아 neutral free base가 상온에서 고체일 가능성을 시사하지만, 이는 모델값에서의 추론이며 실측 상태 판정이 아니다. 이는 측정값이 아닌 screening estimates다. service API는 degraded request handling 상태를 표시했고, salt/polymorph/실험 압력 효과를 반영한 결과가 아니다. 원본 응답과 SHA-256은 `results/epi_suite_metoprolol/`에 있다.

## 재현 파일

- 비교 데이터: `results/candidate_screening/metoprolol_model_patent_condition_comparison.csv`
- ASKCOS 원본 응답: 비교 CSV의 `askcos_source` 참조
- 입력: `skill/synthesis-report/inputs/askcos_metoprolol_step2_fp.json`, `askcos_metoprolol_step3_fp.json`
- 생성 스크립트: `skill/synthesis-report/scripts/build_metoprolol_evidence.py`
- 범용 구조·결과 폴더 준비: `skill/synthesis-report/scripts/prepare_target.py`; 미실행 모델은 `not_run`으로 기록한다.
- 기존 MOPAC 3D 구조 export: `skill/synthesis-report/scripts/render_mopac_geometry.py`; 입력은 기존 `.out` 최종 좌표이며 계산을 재실행하지 않는다.
- 특허: [US6252113B1](https://patents.google.com/patent/US6252113B1/en), [US20090247642A1](https://patents.google.com/patent/US20090247642A1/en)
