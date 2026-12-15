# 후보 약물 비교 및 선정안

작성일: 2026-12-15. 이는 **선정 제안**이며 최종 약물 확정이 아니다.

## 비교 근거

AiZynthFinder 4.4.1은 Propranolol, Lidocaine, Metoprolol 세 구조 모두에서 ZINC stock snapshot상 solved 경로를 찾았지만, 모든 제안 반응은 `0.0 Unrecognized`다. Route score는 경로 탐색 점수이며 수율, 실험 성공 확률 또는 상업적 조달 가능성을 뜻하지 않는다. 따라서 독립적인 문헌 근거와 Parrot의 조건 출력까지 함께 본다.

| 후보 | AiZynthFinder 실제 결과 | 독립 경로 검토 | Parrot CPU 조건 결과 | 프로젝트 적합성 |
|---|---|---|---|---|
| Propranolol | 1단계, 2/2 terminal nodes stock-flagged, score 0.99763 | 모델의 naphthol + N-isopropyl azetidinol 제안은 특허의 epichlorohydrin/glycidyl ether 경로와 다르다. 모델 반응은 미확인. | 미실행. 화학적 선례가 없어 조건 모델 입력에서 제외했다. | 낮음. 탐색 결과와 문서 경로의 불일치가 크다. |
| Lidocaine | 1단계, 2/2 stock-flagged, score 0.99763 | 모델이 제안한 chloroacetamide + diethylamine 마지막 단계는 특허에 명시되어 있다. 다만 모델 시작물은 이미 합성된 중간체라 단순 원료부터의 완결 경로가 아니다. | Top-1 solvent `CCO` (ethanol), raw score -2.3925. 선택된 설정은 온도 출력을 끈다. 인용 특허의 한 공정은 n-hexane reflux를 사용하므로 모델 용매 예측은 그 사례와 일치하지 않는다. | 중간. 간결하고 반응 하나는 문헌 지지가 있으나 경로 범위가 좁고 조건이 문헌과 다르다. |
| Metoprolol | 3단계, 4/4 terminal nodes stock-flagged, score 0.98655 | AiZynthFinder의 후반 두 단계인 p-(2-methoxyethyl)phenol + epichlorohydrin → glycidyl ether → isopropylamine opening은 특허에 문서화되어 있다. 모델이 epichlorohydrin을 allyl chloride + mCPBA로 만들려는 첫 단계는 이 문헌 경로에서 요구되지 않으며 별도 검증이 없다. | Epichlorohydrin/phenol 단계 Top-1 물 (`O`) + NaOH (`[Na+].[OH-]`), score -1.224로 특허의 수성 염기 조건과 맞는다. Epoxide/isopropylamine 단계 Top-1 isopropanol, score -1.2225로 특허의 isopropanol 공정과 맞는다. 온도는 미출력. | 높음(잠정). 모델의 문제 있는 upstream 제안을 제외하고, 문헌 근거 있는 두 단계에서 route/condition 결과를 비교할 수 있다. |

Parrot 점수는 원시 beam-ranking score다. 이는 수율이나 보정된 확률이 아니며 서로 다른 반응의 점수 크기를 직접 비교하지 않는다. Parrot은 USPTO condition 설정으로 실행했고 이 세 입력이 학습 범위 안에 있는지 개별 검증하지 못했으므로, 예측은 탐색적 결과로만 취급한다.

수율 모델은 이번 후보 반응들에 실행 가능한 적용 결과를 제공하지 않았다. DRFP의 USPTO-AZ benchmark 및 Yield-BERT의 Buchwald–Hartwig HTE 평가 수치를 약물 경로 수율로 전용하지 않는다. ASKCOS는 Docker 설치 게이트로 아직 미실행이다.

## 잠정 제안

**Metoprolol을 최종 선정 후보로 우선 제안한다.** AiZynthFinder의 모든 3단계를 그대로 승인해서가 아니다. 의심스러운 epichlorohydrin 생성 단계를 제외하고, 문헌에 직접 근거가 있는 epichlorohydrin O-alkylation과 glycidyl ether의 isopropylamine opening 두 단계를 프로젝트 분석 범위로 삼을 수 있기 때문이다. Parrot의 두 top-1 reagent/solvent 출력은 확인한 특허의 수성 염기 조건 및 isopropanol 조건과 각각 맞는다. 온도 등 전체 공정은 출력되지 않았으며, 예측은 실험 조건 증명이 아니다.

Lidocaine은 강한 대안이다. 다만 확보된 AiZynth 경로는 advanced chloroacetamide intermediate에서 시작하고, Parrot이 택한 ethanol은 확인한 특허 예의 n-hexane과 다르다. Propranolol은 현재 route mismatch가 커서 우선순위가 가장 낮다.

이 제안은 **사용자 확인을 기다리는 잠정 순위**다. ASKCOS 실행 가능 여부와 추가 독립 합성 자료를 확인한 뒤 최종 선정 요청을 해야 한다. 실제 제조 가능성, 안전성 또는 최적 공정을 입증한 결과가 아니다.

## 2026-12-16 ASKCOS 및 특허 수율 추가 증거

ASKCOS Docker CPU inference가 Metoprolol 두 문헌 단계에서 모두 성공했다. Glycidylation 반응의 top-1 condition에는 물과 sodium hydroxide가 포함되고, epoxide-opening 반응의 top-1 condition은 추가 agent가 없다. Parrot의 동일 두 반응 top-1 결과는 각각 물/수산화나트륨, isopropanol이다. 이들은 조건 추천이며 점수는 수율이 아니다. ASKCOS 온도 단위는 응답에서 확인되지 않았다.

US6252113B1은 glycidyl ether 중간체의 이론 수율 약 80%(GC 순도 98%)와 metoprolol base의 이론 수율 약 95%(순도 96%)를 보고한다. 해당 값은 실험 특허 데이터이고 모델 출력이 아니다. 응답 원본과 비교는 `report/metoprolol_model_patent_comparison_2026-12-16.md` 및 `results/candidate_screening/metoprolol_model_patent_condition_comparison.csv`를 본다.

이에 따라 Metoprolol의 문헌 지지되는 두-step 사례가 더 강해졌지만, **최종 약물은 여전히 확정되지 않았다**. ASKCOS 결과가 특허를 독립적으로 재현하거나 실험 수율을 예측했다고 주장하지 않는다.

## 출처 및 원자료

- AiZynthFinder raw trees and summary: `results/candidate_screening/`
- Parrot reviewed input manifest: `results/candidate_screening/condition_inputs_chemistry_reviewed.json`
- Parrot full output/status/log: `results/candidate_screening/parrot_candidate_conditions_2026-12-15.csv`, `_status.json`, `.log`
- Lidocaine final step: [CN110938012A](https://patents.google.com/patent/CN110938012A/en)
- Metoprolol route: [US6252113B1](https://patents.google.com/patent/US6252113B1/en), [US20090247642A1](https://patents.google.com/patent/US20090247642A1/en)
- Run environment, command, commit and hashes: `logs/wsl_model_execution_2026-12-15.md`
