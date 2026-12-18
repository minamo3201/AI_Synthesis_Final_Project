# Metoprolol 최종 합성 분석 보고서

**대상:** Metoprolol (자유 염기, 입체화학 미지정)
**SMILES:** `COCCc1ccc(OCC(O)CNC(C)C)cc1`
**분자식:** C₁₅H₂₅NO₃
**분자량:** 267.369 g/mol〔근거: target_input〕
**작성일:** 2026-12-18
**저자:** Solar Pro 4 (max) — `skill/synthesis-report/SKILL.md` 및 프로젝트 증거 자료에 따라 생성. 모델 식별자: `upstage/solar-pro4`, `--variant max`〔근거: model_versions〕

---

## 1. 대상 선정 근거

Metoprolol은 β₁-선택적 차단제로, 두 단계의 친핵성 치환 반응이 포함된 비교적 단순한 합성 경로를 갖는다. 사용자는 2026-12-16에 Metoprolol을 최종 분석 대상으로 확정했으며, 본 보고서는 해당 확정에 따른다. 입체는 SMILES에 명시되지 않았으므로 분석에서 자유 염기·입체 미지정으로 취급한다.〔근거: target_input〕

---

## 2. 구조 및 입력 검증

RDKit(프로젝트 실행 환경, Python 3.12)으로 입력 SMILES를 파싱·검증했으며, canonical SMILES·재구성 분자식·분자량을 `results/metoprolol/input.json`에 저장했다.〔근거: target_input〕

**Metoprolol 구조:**

![Metoprolol 2D 구조](../results/metoprolol/figures/structure.png)

**검증 정보:**

| 항목 | 값 |
|---|---|
| 입력 SMILES | `COCCc1ccc(OCC(O)CNC(C)C)cc1` |
| Canonical SMILES | `COCCc1ccc(OCC(O)CNC(C)C)cc1` |
| 분자식 | C₁₅H₂₅NO₃ |
| 분자량 | 267.369 g/mol〔근거: target_input〕 |
| 검증 도구 | RDKit |
| 검증 일시 (UTC) | 2026-12-15T20:14:30.464087+00:00 |

**이름–구조 확인 표:**〔근거: target_input, chemical_identity_registry〕

| 물질 | 표시 이름 | SMILES | 출처 |
|---|---|---|---|
| 목표 생성물 | Metoprolol | `COCCc1ccc(OCC(O)CNC(C)C)cc1`〔근거: target_input, chemical_identity_registry〕 | input.json |
| 출발 물질 1 | 4-(2-methoxyethyl)phenol | `COCCc1ccc(O)cc1`〔근거: target_input, chemical_identity_registry〕 | chemical_identity_registry.json |
| 출발 물질 2 | Epichlorohydrin | `ClCC1CO1`〔근거: target_input, chemical_identity_registry〕 | chemical_identity_registry.json |
| 중간체 | Metoprolol glycidyl ether | `COCCc1ccc(OCC2CO2)cc1`〔근거: target_input, chemical_identity_registry〕 | chemical_identity_registry.json |
| 시약 | Isopropylamine | `CC(C)N`〔근거: target_input, chemical_identity_registry〕 | chemical_identity_registry.json |
| AiZynthFinder R3 분기 전구체 | 3-chloroperoxybenzoic acid | `O=C(OO)c1cccc(Cl)c1`〔근거: target_input, chemical_identity_registry〕 | chemical_identity_registry.json |
| AiZynthFinder R3 분기 전구체 | Allyl chloride | `C=CCCl`〔근거: target_input, chemical_identity_registry〕 | chemical_identity_registry.json |

> 이 화합물은 과산화벤조산 골격에 염소가 치환된 구조이며, 이름이 원자 연결과 맞지 않는 유사 발음 화합물로 부르지 않는다. 이름은 모델 텍스트보다 확인된 구조와 원자료를 따른다.〔근거: chemical_identity_registry〕

---

## 3. 합성 경로 — AiZynthFinder (역합성, R 번호)

AiZynthFinder 4.4.1(package_version: `AiZynthFinder 4.4.1; ONNX Runtime 1.32.0`; Commit `21ff546d5f22331b078390a2f12dc04defc3f39c`, branch `master`; 공식 URL: <https://github.com/MolecularAI/aizynthfinder>)을 Windows 11 CPU 환경(CPUExecutionProvider)에서 Metoprolol SMILES 대상으로 실제 검색했다.〔근거: model_versions, aizynthfinder〕 검색은 4개 전구체 스톡을 모두 표시했으며 상위 경로는 3단계 반응으로 구성된다. AiZynthFinder는 제품에서 출발물질 쪽으로 펼치는 **retrosynthesis(역합성)**이며, 해당 결과 노드는 대상에 가까운 단계부터 `R1`, `R2`, `R3`로 표기한다.

**상위 경로 요약 (R 번호, 역합성 방향):**

| R 단계 | 반응 (풀어서) | 생성물 ← 반응물 | 전구체 | 스톡 표시 |
|---|---|---|---|---|
| R1 (최종, 대상에 가장 가까움) | 에폭사이드 개환 → Metoprolol | Metoprolol ← Metoprolol glycidyl ether + Isopropylamine | Isopropylamine + Metoprolol glycidyl ether 중간체 | Isopropylamine: stock / 중간체: non-stock |〔근거: aizynthfinder〕 |
| R2 | 글리시딜 에터 형성 | Metoprolol glycidyl ether ← 4-(2-methoxyethyl)phenol + Epichlorohydrin | 4-(2-methoxyethyl)phenol + Epichlorohydrin | Phenol: stock / Epichlorohydrin: non-stock |〔근거: aizynthfinder〕 |
| R3 (검증되지 않은 모델 가설 분기) | Epichlorohydrin 전구체 분해 | Epichlorohydrin ← Allyl chloride + 3-chloroperoxybenzoic acid | Allyl chloride + 3-chloroperoxybenzoic acid | 두 전구체 모두 stock |〔근거: aizynthfinder〕 |

**검색 수치:**

| 지표 | 값 | 참고 |
|---|---|---|
| 경로 상태 점수 | 0.98655〔근거: aizynthfinder〕 | 수율·확률이 아니며 경로 순위 점수임 〔근거: aizynthfinder〕 |
| 반응 수 | 3〔근거: aizynthfinder〕 | |
| 전구체 수 | 4〔근거: aizynthfinder〕 | |
| 스톡 등재 전구체 수 | 4〔근거: aizynthfinder〕 | 스냅샷 소속 표시이며 구매 가능성 보증이 아님 |
| 반응 분류 라벨 | Unrecognized (0.0)〔근거: aizynthfinder〕 | 모델이 해당 반응 유형을 인식하지 못함 |

**Search score 0.98655는 수율 예측값이 아니다.** 경로 순위는 정책 가중치와 스톡 정보에 의존하며 반응의 실험 수율과 독립된 지표다. 반응 분류가 Unrecognized인 것은 해당 반응 템플릿이 학습 라이브러리에서 특정 유형으로 분류되지 않았음을 뜻하며, 경로 유효성을 보증하거나 부정하지 않는다.〔근거: aizynthfinder〕

**단계별 번호 체계(crosswalk):**〔근거: stage_crosswalk〕

- AiZynthFinder `R1` → 특허/문헌 순방향 `F2` (에폭사이드 개환 단계)
- AiZynthFinder `R2` → 특허/문헌 순방향 `F1` (글리시딜화 단계)
- AiZynthFinder `R3` → 특허 단계 없음 (검증되지 않은 모델 가설 분기)

**두 단계 합성 경로 그림 (R2→R1 핵심 경로, F1→F2에 대응):**

![Metoprolol 두 단계 경로](../results/candidate_screening/figures/metoprolol_two_step_route.png)

실제 Metoprolol glycidyl ether 중간체를 거치는 2단계 핵심 경로(R2→R1, 특허 F1→F2)는 위 그림과 같다. R3 분기는 epichlorohydrin의 실험실 전구체를 제안하는 모델 가설이나, 특허 공정(US6252113B1)에서는 epichlorohydrin을 직접 공급 원료로 사용하므로 실제 분석 초점은 R2/R1(특허 F1/F2)에 둔다. R3 분기는 독립된 원문/실험 근거가 없어 **검증되지 않은 모델 가설**로 표시한다.〔근거: stage_crosswalk, aizynthfinder〕

---

## 4. 반응 조건 — ASKCOS 및 Parrot (순방향, F 번호)

### 4.1 ASKCOS Context Recommender

특허/문헌 공정은 출발물질에서 제품으로 진행하는 **forward synthesis(순방향 합성)**이며 `F1`, `F2`로 표기한다.〔근거: stage_crosswalk〕

ASKCOS context recommender(Commit `d3422bf7681d6dd62abec214ac2ddbb319d6031f`, branch `main`; 공식 URL: <https://gitlab.com/mlpds_mit/askcosv2/context_recommender>)를 WSL2 Ubuntu 24.04.5, Docker 29.1.3 CPU 환경에서 실행했다.〔근거: model_versions, askcos_context_recommender〕 Metoprolol glycidylation(Step 2, 특허 F1)과 epoxide opening(Step 3, 특허 F2) 각각에 대해 실제 HTTP 추론 요청 2건을 수행했으며, 각 응답은 HTTP 200 성공, 상위 10개 조건 목록이다. 원본 JSON과 상태 기록은 `results/model_smoke_tests/askcos/`에 있다.

ASKCOS/Parrot의 조건 추천 결과는 반응의 순방향(F 번호)으로 표기한다. ASKCOS Step 2 → F1, ASKCOS Step 3 → F2.〔근거: stage_crosswalk〕

**F1 — Glycidylation (epichlorohydrin + 4-(2-methoxyethyl)phenol, 특허 Step 1 대응):**〔근거: askcos_context_recommender, patent〕

ASKCOS 최우선 조건:〔근거: askcos_context_recommender〕

| 항목 | 값 |
|---|---|
| 반응물 1 | Epichlorohydrin (ClCC1CO1), 양 2.717〔근거: askcos_context_recommender〕 (원본 단위 미확인) |
| 반응물 2 | 4-(2-methoxyethyl)phenol (COCCc1ccc(O)cc1), 양 1.0〔근거: askcos_context_recommender〕 |
| 추가 agent 1 | O (물), 양 48.576〔근거: askcos_context_recommender〕 (원본 단위 미확인) |
| 추가 agent 2 | O[Na] ( 수산화나트륨 유래), 양 1.418〔근거: askcos_context_recommender〕 (원본 단위 미확인) |
| 온도 (원시 값) | 323.395〔근거: askcos_context_recommender〕 (단위 미확인 — °C로 가정하지 않음) |
| 순위 점수 | 0.05562〔근거: askcos_context_recommender〕 (조건 순위 지표, 수율 아님) |

**F2 — Epoxide opening (glycidyl ether + isopropylamine, 특허 Step 2 대응):**〔근거: askcos_context_recommender, patent〕

ASKCOS 최우선 조건:〔근거: askcos_context_recommender〕

| 항목 | 값 |
|---|---|
| 반응물 1 | Isopropylamine (CC(C)N), 양 4.715〔근거: askcos_context_recommender〕 (원본 단위 미확인) |
| 반응물 2 | Metoprolol glycidyl ether 중간체, 양 1.0〔근거: askcos_context_recommender〕 |
| 추가 agent | 없음 (최우선)〔근거: askcos_context_recommender〕 |
| 온도 (원시 값) | 347.139〔근거: askcos_context_recommender〕 (단위 미확인) |
| 순위 점수 | 0.27417〔근거: askcos_context_recommender〕 (조건 순위 지표, 수율 아님) |

ASKCOS 응답의 온도·조성량 단위는 API 원본에서 확인되지 않아 원시 숫자로 보존하며 단위를 추정하지 않는다. ASKCOS 응답의 temperature 원시 값을 문헌 공정 온도와 직접 비교하지 않는다.〔근거: askcos_context_recommender, additional_analyses_and_harness_review_2026-12-16〕

### 4.2 Parrot

Parrot(Commit `0fb2325567e21011589641544e32427c8244e2a9`, branch `master`; 공식 URL: <https://github.com/wangxr0526/Parrot>)를 WSL2 Ubuntu 24.04, 격리 CPU Python 환경에서 실행했다.〔근거: model_versions, parrot〕 두 반응 각각에 대해 전체 15개 조건 순위를 얻었다. 온도 예측은 이 실행 설정에서 비활성화되었으므로 온도 열을 공란으로 유지한다(누락이나 0이 아님). Parrot Step 2 → F1, Parrot Step 3 → F2.〔근거: stage_crosswalk〕

**F1 Parrot 최우선:**

| 항목 | 값 |
|---|---|
| 용매 | O (물)〔근거: parrot〕 |
| 시약 | [Na⁺].[OH⁻] (수산화나트륨)〔근거: parrot〕 |
| 순위 점수 | −1.224〔근거: parrot〕 (순위 지표, 수율 아님) |

**F2 Parrot 최우선:**

| 항목 | 값 |
|---|---|
| 용매 | CC(C)O (Isopropanol)〔근거: parrot〕 |
| 시약 | 없음〔근거: parrot〕 |
| 순위 점수 | −1.2225〔근거: parrot〕 (순위 지표, 수율 아님) |

### 4.3 모델 조건 비교와 특허 문헌

| 단계 (F 번호) | ASKCOS 최우선 | Parrot 최우선 | 특허 US6252113B1 |
|---|---|---|---|
| F1 (Glycidylation) | 물 + NaOH 경향, 원시 온도 323.40〔근거: askcos_context_recommender〕 | 물 + NaOH, 순위 −1.224〔근거: parrot〕 | Epichlorohydrin + 4-(2-methoxyethyl)phenol, 수성 50% NaOH, ~50→60°C; 중간체 이론 수율 약 80%, GC 순도 98% 〔근거: patent〕 |
| F2 (Epoxide opening) | 추가 agent 없음, 원시 온도 347.14〔근거: askcos_context_recommender〕 | Isopropanol 용매, 순위 −1.2225〔근거: parrot〕 | Isopropylamine (3–6 당량) + isopropanol, 환류 2–5시간; metoprolol base 이론 수율 약 95%, 순도 96% 〔근거: patent〕 |

ASKCOS F1의 물/NaOH 추천과 Parrot의 물/NaOH는 특허의 수성 NaOH 환경과 질적으로 부합한다. ASKCOS F2는 추가 agent 없는 조건을 1위로 반환했지만, Parrot은 isopropanol을 최상단 용매로 제시해 특허의 isopropanol 환류 사용과 질적으로 일치한다. 모델 조건은 온도·시간·투입량 전체를 특허 그대로 재현하지 않으며, 조건을 완전히 결정하는 값이 아니다.〔근거: askcos_context_recommender, parrot, patent〕

---

## 5. 수율 적용성 판정

### 5.1 Yield-BERT

Yield-BERT(`rxn_yields`, Commit `d9e6b87ce1b881978490d68bfc00021e3b48127a`, branch `master`; 공식 URL: <https://github.com/rxn4chemistry/rxn_yields>)의 현재 체크포인트는 Buchwald–Hartwig HTE(FullCV_01_split_2768, checkpoint-1730-epoch-10)에 해당한다.〔근거: model_versions, yield_bert〕 Metoprolol 경로의 glycidylation(SN2 유형)과 epoxide opening(친핵성 개환)은 이 체크포인트 학습 범위와 반응 유형이 다르다. 따라서 **Metoprolol 경로 반응에 대한 Yield-BERT 예측은 실행하지 않았으며(not_run), 학습 범위 밖이므로 적용 불가(inapplicable)**로 판정한다.

별도 벤치마크 실행(Buchwald–Hartwig HTE 1,188건 held-out, CPU, PyTorch 2.10.0+cpu, Transformers 4.51.3, Python 3.12.10) 결과는 다음과 같으며, Metoprolol 예측이 아닌 **별도 데이터셋 벤치마크**로만 제시한다:〔근거: yield_bert〕

| 지표 | 값 |
|---|---|
| MAE | 4.209542 percentage points〔근거: yield_bert〕 |
| R² | 0.948237〔근거: yield_bert〕 |
| 학습 수율 평균 | 32.710%〔근거: yield_bert〕 |
| 학습 수율 표준편차 | 27.162%〔근거: yield_bert〕 |
| 테스트 건수 | 1,188〔근거: yield_bert〕 |

### 5.2 DRFP

DRFP(Commit `f3b713446a3c869d56d1f40ae4884e5ade796c83`, branch `main`; 공식 URL: <https://github.com/reymond-group/drfp>)는 반응 지문 표현이다.〔근거: model_versions, drfp〕 단독으로는 학습된 수율 모델이 아니며, 지문을 수율로 부르지 않는다. 현재 확보된 AZ 분할 벤치마크(DRFP 2048/radius-3/H-explicit + RandomForestRegressor, 577 훈련/검증 + 225 테스트) 결과는 별도 데이터셋 결과이며 Metoprolol 예측이 아니다:

| 지표 | 값 |
|---|---|
| MAE | 20.804731 percentage points〔근거: drfp〕 |
| R² | 0.231522〔근거: drfp〕 |
| 기준선 MAE (상수 예측) | 26.362973 percentage points〔근거: drfp〕 |
| 기준선 R² | −0.062333〔근거: drfp〕 |

Metoprolol 경로 반응에 대한 DRFP 수율 예측은 **not_run / inapplicable**이다. `--reaction` 옵션으로 얻는 숫자는 번들 AZ 훈련 분할 기반 진단값이며, Metoprolol 반응의 학습 범위 일치가 확인되지 않았으므로 유효 수율로 제시하지 않는다.〔근거: drfp〕

### 5.3 수율 출처 구분 요약

| 출처 | 분류 | Metoprolol 관련 값 | 근거 |
|---|---|---|---|
| US6252113B1 특허 | 실험 보고값 | F1(글리시딜화) 이론 수율 약 80%, GC 순도 98%; F2(에폭사이드 개환) 이론 수율 약 95%, 순도 96% | 〔근거: patent〕 |
| AiZynthFinder 경로 점수 | 모델 순위 점수 (수율 아님) | 0.98655 (경로 상태 점수)〔근거: aizynthfinder〕 | 〔근거: aizynthfinder〕 |
| ASKCOS 순위 점수 | 조건 순위 지표 (수율 아님) | F1: 0.05562; F2: 0.27417〔근거: askcos_context_recommender〕 | 〔근거: askcos_context_recommender〕 |
| Parrot 순위 점수 | 조건 순위 지표 (수율 아님) | F1: −1.224; F2: −1.2225〔근거: parrot〕 | 〔근거: parrot〕 |
| Yield-BERT | 적용 불가 / 미실행 | Metoprolol 경로에 대한 예측 없음 | 〔근거: yield_bert, model_versions〕 |
| DRFP | 적용 불가 / 미실행 | Metoprolol 경로에 대한 예측 없음 | 〔근거: drfp, model_versions〕 |

---

## 6. 특허 실험 수율 (문헌값)

US6252113B1 working example은 Metoprolol 자유 염기 합성을 다음 두 단계(F1, F2)로 보고한다. 이 값은 **모델 예측이 아니라 특허 문헌의 실험 보고값**이다.〔근거: patent〕

**F1 — Glycidylation (특허 기준 Step 1):**

4-(2-methoxyethyl)phenol과 epichlorohydrin(약 1.45 당량)〔근거: patent〕을 물에서 약 50°C〔근거: patent〕로 가열한 후, 50% NaOH(약 1.4 당량)〔근거: patent〕를 약 3시간에 걸쳐〔근거: patent〕 첨가하면서 mixture를 약 60°C〔근거: patent〕까지 상승시키고, 약 60°C에서 1시간 더〔근거: patent〕 교반한다. 감압 증류로 glycidyl ether 중간체를 분리하며, **이론 수율 약 80%, GC 순도 98%**〔근거: patent〕를 보고한다.

**F2 — Epoxide opening (특허 기준 Step 2):**

Epoxide 중간체와 isopropylamine(3–6 당량)〔근거: patent〕을 isopropanol에서 2–5시간〔근거: patent〕 환류한다. **Metoprolol base 이론 수율 약 95%, 순도 96%**〔근거: patent〕를 보고한다.

특허 원문: [US6252113B1](https://patents.google.com/patent/US6252113B1/en), [US20090247642A1](https://patents.google.com/patent/US20090247642A1/en).

---

## 7. 모델 실행 상태 총괄

| 모델 | 상태 | 적용 가능성 | Metoprolol 대상 실제 실행 여부 | 공식 저장소 URL |
|---|---|---|---|---|
| AiZynthFinder | success | applicable_to_stated_task | 실제 CPU 경로 검색 실행 완료 | <https://github.com/MolecularAI/aizynthfinder> (branch `master`, commit `21ff546d5f22331b078390a2f12dc04defc3f39c`; package_version: `AiZynthFinder 4.4.1; ONNX Runtime 1.32.0`) 〔근거: model_versions〕 |
| SynthEx | not_run | not_assessed | 라이브 Metoprolol 추론 미실행. 공식 오프라인 데모는 시뮬레이션이며 대상 추론으로 간주하지 않음. 구성된 Gemini API 경로는 계정 인증·유료 서비스 필요. package_version: `uv 0.12.9 for offline environment (see logs)` | <https://github.com/schwallergroup/synthex> (branch `submission`, commit `e4ff392ef0e9bdd58799922444901d6e76e5e6fd`) 〔근거: model_versions〕 |
| ASKCOS context recommender | success | applicable_to_stated_task | 실제 CPU 조건 추론 2건 완료 (HTTP 성공) | <https://gitlab.com/mlpds_mit/askcosv2/context_recommender> (branch `main`, commit `d3422bf7681d6dd62abec214ac2ddbb319d6031f`) 〔근거: model_versions〕 |
| Parrot | success | applicable_to_stated_task | 실제 CPU 조건 순위 2건 완료〔근거: parrot〕 | <https://github.com/wangxr0526/Parrot> (branch `master`, commit `0fb2325567e21011589641544e32427c8244e2a9`) 〔근거: model_versions〕 |
| Yield-BERT | not_run | inapplicable | Metoprolol 반응은 체크포인트 학습 범위 밖. 별도 HTE 벤치마크만 실행 | <https://github.com/rxn4chemistry/rxn_yields> (branch `master`, commit `d9e6b87ce1b881978490d68bfc00021e3b48127a`) 〔근거: model_versions〕 |
| DRFP | not_run | inapplicable | Metoprolol 경로 수율 예측 없음. 별도 AZ 벤치마크만 실행 | <https://github.com/reymond-group/drfp> (branch `main`, commit `f3b713446a3c869d56d1f40ae4884e5ade796c83`) 〔근거: model_versions〕 |

### SynthEx 상태 명시 (필수 진술)

라이브 SynthEx Metoprolol 추론은 **실행하지 않았다(not_run)**. 공식 제공 오프라인 데모는 시뮬레이션이며 대상 추론으로 취급하지 않는다. 이 구분은 본 보고서에서 필수 진술이다. 구성된 Gemini 3.1 Pro Preview API 모델 경로는 무료 티어가 없고 계정 인증·지급 수단이 필요하여 실제 호출을 수행하지 않았다.〔근거: model_versions, synthex_demo_2026-12-15〕

---

## 8. MOPAC PM7 계산

MOPAC 23.2.6(conda-forge, Apache-2.0)을 WSL2 Ubuntu 24.04.5 CPU에서 실행해 경로 관련 5종 중성 분자의 기체상 PM7 기하 최적화를 완료했다. 좌표는 RDKit ETKDGv3 시드 → MMFF94s conformer 최소화로 초기화했으며, PRECISE, GNORM=0.1 조건이다. 계산을 다시 실행하지 않았고, 기존 `.out` 출력의 SHA 해시 및 원자 순서를 재검증했다.〔근거: mopac_pm7〕

**5종 종 요약:**〔근거: mopac_pm7〕

| 종 | SMILES | 원자 수(H 포함) | HOF (kcal/mol) | HOMO (eV) | LUMO (eV) | 쌍극자 (D) | 기울기 노름 |
|---|---|---|---|---|---|---|---|
| Metoprolol (생성물) | `COCCc1ccc(OCC(O)CNC(C)C)cc1` | 44〔근거: mopac_pm7〕 | −124.68954〔근거: mopac_pm7〕 | −8.786〔근거: mopac_pm7〕 | 0.246〔근거: mopac_pm7〕 | 4.011〔근거: mopac_pm7〕 | 0.09361〔근거: mopac_pm7〕 |
| 4-(2-methoxyethyl)phenol | `COCCc1ccc(O)cc1` | 23〔근거: mopac_pm7〕 | −71.04949〔근거: mopac_pm7〕 | −9.019〔근거: mopac_pm7〕 | 0.008〔근거: mopac_pm7〕 | 0.348〔근거: mopac_pm7〕 | 0.09726〔근거: mopac_pm7〕 |
| Epichlorohydrin | `ClCC1CO1` | 10〔근거: mopac_pm7〕 | −25.12150〔근거: mopac_pm7〕 | −10.784〔근거: mopac_pm7〕 | 0.506〔근거: mopac_pm7〕 | 3.211〔근거: mopac_pm7〕 | 0.06998〔근거: mopac_pm7〕 |
| Isopropylamine | `CC(C)N` | 13〔근거: mopac_pm7〕 | −15.25455〔근거: mopac_pm7〕 | −9.290〔근거: mopac_pm7〕 | 3.591〔근거: mopac_pm7〕 | 1.681〔근거: mopac_pm7〕 | 0.07571〔근거: mopac_pm7〕 |
| Metoprolol glycidyl ether 중간체 | `COCCc1ccc(OCC2CO2)cc1` | 31〔근거: mopac_pm7〕 | −74.01297〔근거: mopac_pm7〕 | −8.672〔근거: mopac_pm7〕 | 0.389〔근거: mopac_pm7〕 | 0.911〔근거: mopac_pm7〕 | 0.09558〔근거: mopac_pm7〕 |

**해석 경계:** 위 수치는 고립 분자 기체상 PM7 기술자이며, 반응 장벽·속도·용매 효과·실험 조건·실험 수율을 뜻하지 않는다. 조성이 다른 종의 HOF를 직접 빼서 반응 에너지로 해석하지 않았다. 그림 출처: `results/candidate_screening/figures/mopac_pm7_descriptors.png`, `results/metoprolol/figures/metoprolol_mopac_pm7_3d.png`.〔근거: mopac_pm7〕

---

## 9. EPI Suite 물성 추정

EPI Suite Web beta public endpoint(`physicalProperties` 모듈, MPBPWIN v1.44)를 사용해 Metoprolol 자유 염기 및 경로 구성 물질 7종에 대한 BP·MP 추정을 요청했다. 모든 요청은 HTTP 200으로 응답했고, `experimentalValues`는 7종 모두 비어 있었다(추정 전용). 서비스 메타데이터는 degraded request handling 상태를 표시했다. 원본 응답·헤더·해시값은 `results/epi_suite_metoprolol/` 및 `results/epi_suite_route_materials/`에 있다.〔근거: epi_suite_mpbpwin, additional_analyses_and_harness_review_2026-12-16〕

**Metoprolol 자유 염기 (중성, 입력 기준) — EPI 선택 추정:**

| 물성 | EPI 선택 추정값 | 기타 추정값 (참고) |
|---|---|---|
| 녹는점 MP | 116.15°C〔근거: epi_suite_mpbpwin〕 | Joback 152.53°C; Gold/Ogle 97.97°C; 산술평균 125.25°C〔근거: epi_suite_mpbpwin〕 |
| 끓는점 BP (상압) | 362.44°C〔근거: epi_suite_mpbpwin〕 | — |
| 25°C 증기압 | 2.8772183047113884×10⁻⁷ mmHg〔근거: epi_suite_mpbpwin〕 | — |

MP 추정값(116.15°C)이 25°C보다 높아 중성 자유 염기가 상온에서 고체일 가능성을 시사하지만, 이는 모델 추정에서의 추론이며 **실측 상태 판정이 아니다**. 동일 solid form·압력 조건의 검증된 실측 MP/BP 자료를 이번 확인에서 채택하지 못했다. Salt·hydrate·solvate·polymorph 값은 중성 입력과 비교하지 않는다.〔근거: epi_suite_mpbpwin〕

**경로 구성 물질 EPI 추정과 문헌 대조 요약:**

| 물질 | EPI MP (°C) | 문헌 MP (°C) | EPI BP (°C) | 문헌 BP (°C) | 판단 |
|---|---|---|---|---|---|
| 4-(2-methoxyethyl)phenol | 47.05〔근거: epi_suite_mpbpwin〕 | TCI 41–45; 참고 42〔근거: additional_analyses_and_harness_review_2026-12-16〕 | 248.39〔근거: epi_suite_mpbpwin〕 | TCI 125°C/3 mmHg (상압 미확인)〔근거: additional_analyses_and_harness_review_2026-12-16〕 | MP 근사; BP 압력 기준 상이 |
| Epichlorohydrin | −58.39〔근거: epi_suite_mpbpwin〕 | Canada −57.2~−57.26〔근거: additional_analyses_and_harness_review_2026-12-16〕 | 123.37〔근거: epi_suite_mpbpwin〕 | NIST 116.05~116.85〔근거: additional_analyses_and_harness_review_2026-12-16〕 | MP 근접; BP 높음 |
| Glycidyl ether 중간체 | 67.46〔근거: epi_suite_mpbpwin〕 | 미확인〔근거: additional_analyses_and_harness_review_2026-12-16〕 | 289.15〔근거: epi_suite_mpbpwin〕 | 미확인 (특허 ≤190°C/20 mmHg 증류는 상압 BP 아님)〔근거: additional_analyses_and_harness_review_2026-12-16〕 | EPI 검증 불가 |
| Isopropylamine | −83.69〔근거: epi_suite_mpbpwin〕 | NIST −101.20〔근거: additional_analyses_and_harness_review_2026-12-16〕 | 47.27〔근거: epi_suite_mpbpwin〕 | NIST 32.85〔근거: additional_analyses_and_harness_review_2026-12-16〕 | 편차 있음 |
| Isopropanol | −89.16〔근거: epi_suite_mpbpwin〕 | NIST −87.40〔근거: additional_analyses_and_harness_review_2026-12-16〕 | 66.97〔근거: epi_suite_mpbpwin〕 | NIST 82.35〔근거: additional_analyses_and_harness_review_2026-12-16〕 | 편차 있음 |
| Water | 146.26〔근거: epi_suite_mpbpwin〕 | 약 0°C〔근거: additional_analyses_and_harness_review_2026-12-16〕 | 439.86〔근거: epi_suite_mpbpwin〕 | NIST 100.02〔근거: additional_analyses_and_harness_review_2026-12-16〕 | 물리 명백한 outlier |
| Methanol | −101.00〔근거: epi_suite_mpbpwin〕 | NIST −97.15〔근거: additional_analyses_and_harness_review_2026-12-16〕 | 39.35〔근거: epi_suite_mpbpwin〕 | NIST 64.65〔근거: additional_analyses_and_harness_review_2026-12-16〕 | 편차 있음 |

EPI Suite는 이 경로의 저분자 용매·아민 상/끓는점 의사결정 도구로 신뢰하기 어렵다(물의 MP/BP outlier, isopropylamine·methanol BP 큰 편차 등). 모든 EPI 값은 출처·경고와 함께 screening estimate로만 제시하며, 측정값이 아니다. 문헌 참고: NIST Chemistry WebBook, Canada Screening Assessment for Epichlorohydrin, TCI 공급자 규격, EPA EPI Suite.

**공정 조건 관련 참고사항 (조건 권장 아님):**

- 특허 F1은 약 50°C 시작 → 50% NaOH 3시간 첨가 → 약 60°C 유지 → 감압 증류. 4-(2-methoxyethyl)phenol의 보고 MP 41–45°C는 반응 온도 범위에서 MP보다 높아 액체 영역에 있을 수 있으나, 순물질 MP만으로 혼합물 상거동을 단정하지 않는다. Epichlorohydrin 문헌 BP 약 116–117°C는 반응 온도보다 높아 액체로 존재 가능하다. 물이 포함된 매질이며, 상분리·세정·감압 증류는 특허 조작이다.〔근거: patent, additional_analyses_and_harness_review_2026-12-16〕
- 특허 F2는 isopropylamine 3–6 당량 + isopropanol 환류 2–5시간. 순수 isopropanol NIST normal BP 약 82.35°C이나 실제 혼합물 환류 온도는 다를 수 있으며, 이를 반응 온도로 기록하지 않는다. Isopropylamine normal BP 약 32.85°C는 휘발성 참고자료일 뿐, 장비·안전 설계를 이 표로부터 정하지 않는다.〔근거: patent, additional_analyses_and_harness_review_2026-12-16〕
- Methanol은 모델 순위 대안 용매이지 특허 용매가 아니며, BP/MP만으로 isopropanol 대체를 권장하지 않는다.
- 특허 work-up(농축, 물/IBMK 분배, 산성화, 상분리, 염기성화, 유기층 농축, acetone 재용해·여과)은 특허 기록에서 온다. EPI는 이 조건을 검증하지 않았다.〔근거: patent〕

---

## 10. 구조 시각화 — Discovery Studio 및 RDKit/FreeSASA

### 10.1 Discovery Studio Visualizer

BIOVIA Discovery Studio 2025 Client(버전 25.1.0, Dassault Systèmes)가 사용자 컴퓨터에 설치되어 있으며, 기존 MOPAC PM7 기하 SDF(`results/metoprolol/figures/metoprolol_mopac_pm7_geometry.sdf`, 44 원자/44 결합, 중성, V2000, 해시 `1b30ef1a8f8ea3a7a5b3d2d86f85b7258cd676a3dbd0135e9b2b31834a909376`)를 열고 Ball and stick 및 CPK 표현을 저장했다고 사용자가 보고했다. 저장 이미지는 실제 PNG로 검증했으며 원본은 변경하지 않았다.〔근거: discovery_studio_visualizer〕

**보고용 이미지:**

| 이미지 | 원본 파일 | 해상도 | 보고용 crop |
|---|---|---|---|
| Ball and stick | `results/metoprolol/figures/metoprolol_DS_ball_stick.png.png` | 1413×606〔근거: discovery_studio_visualizer〕 | `metoprolol_DS_ball_stick_report.png` (557×234)〔근거: discovery_studio_visualizer〕 |
| CPK | `results/metoprolol/figures/metoprolol_DS_CPK.png.png` | 1408×622〔근거: discovery_studio_visualizer〕 | `metoprolol_DS_CPK_report.png` (601×277)〔근거: discovery_studio_visualizer〕 |

**해석 경계:** 이 이미지는 기존 기체상 PM7 최적화 좌표의 3D 시각화일 뿐이며, 결정 구조·반응성·접근성·속도·선택성의 정량 결과가 아니다. Discovery Studio의 `Structure > Solvent Accessibility`는 프로그램 설명상 단백질 잔기 접근성을 대상으로 하며, 소분자 반응 부위 지표로 사용하지 않았다.〔근거: discovery_studio_visualizer〕

**Discovery Studio 이미지 (보고용 crop):**

![Metoprolol DS Ball and stick](../results/metoprolol/figures/metoprolol_DS_ball_stick_report.png)
![Metoprolol DS CPK](../results/metoprolol/figures/metoprolol_DS_CPK_report.png)

### 10.2 RDKit/FreeSASA 정적 표면 노출 proxy

기존 MOPAC PM7 좌표에 대해 RDKit 2023.09.6 + FreeSASA(Lee-Richards 기본, Bondi 유사 원자 반지름, 1.4 Å probe)로 단일 conformer의 per-atom SASA proxy를 계산했다. 이 결과는 Discovery Studio 산출물이 아니며 반응 접근성·전이 상태·속도·선택성 예측이 아니다. 계산은 MOPAC를 재실행하지 않았다.〔근거: rdkit_reactive_site_sasa_proxy〕

명령줄:

```powershell
.venv/repro-pipeline/Scripts/python.exe skill/synthesis-report/scripts/analyze_reactive_site_accessibility.py
```

**반응 부위별 정적 SASA proxy:**

| 물질 | 반응 부위 | 역할 | 선정 원자 | 원자 SASA (Å²) | 분자 전체 SASA (Å²) | 해석 경계 |
|---|---|---|---|---|---|---|
| 4-(2-methoxyethyl)phenol | Phenolic O | F1 친핵체 | Phenolic O (idx 8) | 33.273〔근거: rdkit_reactive_site_sasa_proxy〕 | 362.902〔근거: rdkit_reactive_site_sasa_proxy〕 | 중성 phenol 단일 구조; 실제 phenoxide 아님 |
| Epichlorohydrin | Chloromethyl C | F1 친전자체 | Chloromethyl C (idx 1) | 2.057〔근거: rdkit_reactive_site_sasa_proxy〕 | 240.363〔근거: rdkit_reactive_site_sasa_proxy〕 | SN2 충돌 단면적·장벽 아님 |
| Glycidyl ether 중간체 | 덜 치환된 epoxide C | F2 기질 | Epoxide C (idx 11) | 13.002〔근거: rdkit_reactive_site_sasa_proxy〕 | 450.899〔근거: rdkit_reactive_site_sasa_proxy〕 | 고립 중간체 conformer; 반응 복합체 아님 |
| Isopropylamine | Primary amine N | F2 친핵체 | Amine N (idx 3) | 14.185〔근거: rdkit_reactive_site_sasa_proxy〕 | 233.287〔근거: rdkit_reactive_site_sasa_proxy〕 | 중성 아민 단일 conformer; 용매화·양성자화 효과 없음 |

서로 다른 분자·조성의 원자 SASA를 직접 반응성 순위로 비교하지 않는다. 결과는 `results/metoprolol/reactive_site_accessibility/analysis.json` 및 `site_sasa.csv`에 보존했다.

---

## 11. 추가 분석 및 하네스 검토

### 11.1 하네스 환경 및 발견 상태

| 하네스 | 설치 버전 | Skill 발견 | 모델 실행 |
|---|---|---|---|
| OpenCode | 1.19.6〔근거: model_versions〕 | `opencode.cmd debug skill`으로 canonical Skill 확인; `opencode.jsonc`가 `./skill`을 가리킴 | 본 OpenCode 세션은 Solar Pro 4 max로 보고서 본문을 작성하고 로컬 최종화(finalize_report.py)를 실행함. 세션·모델·근거 기록은 model_versions.json opencode 항목 참조 |
| Pi | `@mariozechner/pi-coding-agent 0.73.1`〔근거: additional_analyses_and_harness_review_2026-12-16〕 | RPC `get_commands`가 `skill:synthesis-report` 반환 (`.agents/skills` 전달) | 제공자 인증 부재; 실행 미수행 |
| Feynman | 0.5.85〔근거: additional_analyses_and_harness_review_2026-12-16〕 | Pi 기반 skill loader 존재; `doctor` 실행 완료 | Pro-class 모델 ID(Solar Pro 4 포함)를 명시적으로 거부; Solar Pro 4 실행 차단 |

OpenCode·Pi·Feynman 모두 제공자 인증 없이는 모델 추론을 실행할 수 없으며, 이 작업에서는 인증을 구성하지 않았다. Pi용 템플릿은 `skill/synthesis-report/harnesses/pi-upstage.models.template.json`에 있으며 환경 변수 참조만 담고 비밀을 포함하지 않는다. Feynman은 정책상 Pro-class ID를 거부하므로 별칭 우회 없이 Solar Pro 4 실행이 불가능하다. 하네스 비교의 정식 실행은 별도 승인된 제공자 설정 후 가능하다.〔근거: additional_analyses_and_harness_review_2026-12-16〕

### 11.2 Solar Pro 4 reasoning 비교 실험 (참고)

동일 frozen JSON 증거 검사에 대해 4개 설정을 1회씩 시험했다(n=1, 제한적)〔근거: reasoning_comparison〕:

| 설정 | 점수 | 입력 토큰 | 출력 토큰 | 추론 토큰 | 보고 비용 |
|---|---|---|---|---|---|
| Mini 4.5 high | 10/10〔근거: reasoning_comparison〕 | 33,253〔근거: reasoning_comparison〕 | 1,178〔근거: reasoning_comparison〕 | 6,951〔근거: reasoning_comparison〕 | $0.0065769〔근거: reasoning_comparison〕 |
| Pro 4 high | 9/10〔근거: reasoning_comparison〕 | 33,271〔근거: reasoning_comparison〕 | 531〔근거: reasoning_comparison〕 | 4,348〔근거: reasoning_comparison〕 | $0.0158361〔근거: reasoning_comparison〕 |
| Pro 4 max | 9/10〔근거: reasoning_comparison〕 | 33,276〔근거: reasoning_comparison〕 | 871〔근거: reasoning_comparison〕 | 1,055〔근거: reasoning_comparison〕 | $0.0122940〔근거: reasoning_comparison〕 |
| Mini 4.5 max | 10/10〔근거: reasoning_comparison〕 | 33,325〔근거: reasoning_comparison〕 | 1,242〔근거: reasoning_comparison〕 | 9,955〔근거: reasoning_comparison〕 | $0.0078113〔근거: reasoning_comparison〕 |

Pro 4 high와 Pro 4 max 응답 모두 공식 SynthEx 오프라인 데모가 시뮬레이션이며 라이브 대상 추론이 아니라는 구분을 생략했다. 이 때문에 현재 Skill은 해당 구분을 필수 진술로 규정한다. Mini 4.5 max는 이 구분을 포함했다. 각 셀의 n=1이므로 전체 보고서 품질을 예측하지 않는다. 최종 보고서저자는 프로젝트 요구로 Solar Pro 4 max다.〔근거: reasoning_comparison〕

4개 셀의 누적 사용량: 입력 133,125 토큰, 출력 3,822 토큰, 추론 22,309 토큰, 총 159,256 토큰, 제공사 보고 비용 $0.0425183, 총 경과 169.04초, 관측 모델 스텝 4회.〔근거: reasoning_comparison〕

---

## 12. 한계, 실패 및 외부 의존성

### 12.1 실패한·미룬 항목

| 항목 | 상태 | 원인 |
|---|---|---|
| SynthEx 라이브 Metoprolol 추론 | not_run | Gemini API 계정 인증·유료 서비스 필요; 무료 인증 경로 미확인 |
| Yield-BERT Metoprolol 경로 수율 | not_run / inapplicable | 체크포인트가 Buchwald–Hartwig HTE 전용; 경로 반응 유형과 불일치 |
| DRFP Metoprolol 경로 수율 | not_run / inapplicable | 단독 지문이며 번들 AZ 벤치마크 외 대상 반응 학습 범위 미확인 |
| Discovery Studio | 미설치 시 미실행 → 이후 사용자 설치 | 설치 시 공식 등록 양식 필요; 본 보고서 작성 시점에는 사용자 설치 완료 보고 |
| EPI Suite 실측 대조 | 일부 미확인 | Metoprolol 동일 solid form·압력 조건의 검증된 실측 MP/BP 미채택; 중간체 측정값 전무 |
| Pi/Feynman 모델 실행 | not_run | 제공자 인증 부재 |

### 12.2 모델 출력의 해석 한계

- AiZynthFinder 경로 상태 점수 0.98655는 수율·확률이 아니다.〔근거: aizynthfinder〕
- ASKCOS·Parrot 순위 점수는 각 모델 내부 조건 순위 지표이며 수율이 아니다. 서로 다른 모델 점수를 크기로 비교하지 않는다.〔근거: askcos_context_recommender, parrot〕
- ASKCOS 응답 온도·조성량 단위는 원본에서 확인되지 않아 원시 숫자로만 보존하며 단위를 추정하지 않는다.〔근거: askcos_context_recommender, additional_analyses_and_harness_review_2026-12-16〕
- Parrot 조건 설정은 온도 예측을 비활성화했으므로 온도 값이 없다(입력 파일에 온도 열이 없으며, 0으로도 표기되지 않는다).〔근거: parrot〕
- MOPAC 수치는 고립 분자 기체상 기술자이며 반응 에너지·장벽·속도·용매·수율이 아니다.〔근거: mopac_pm7〕
- EPI Suite는 측정값이 아닌 추정이며, 일부 물질에서 큰 편차를 보인다.〔근거: epi_suite_mpbpwin〕

### 12.3 외부 의존성 (GitHub clone만으로 재현 불가)

재현에 필요한 외부 자산·환경은 다음과 같으며 저장소 Git에 포함되지 않는다:

- AiZynthFinder: 모델 가중치·스톡 DB (자산 manifest: `logs/aizynthfinder_assets_manifest.json`)
- ASKCOS: Docker 이미지·로컬 모델 가중치 (이미지 ID 및 로그: `logs/askcos_docker_*.log`)
- Parrot: 체크포인트·전처리 어휘/데이터 (manifest: `logs/parrot_assets_manifest.json`)
- Yield-BERT: Buchwald–Hartwig HTE 체크포인트·원래 워크북 (해시: `results/yieldbert_reference_dataset/heldout_metrics.json`)
- DRFP: AZ 분할 데이터 아티팩트 (해시: `results/drfp_reference_dataset/heldout_metrics.json`)
- MOPAC: 실행 파일·버전 (MOPAC 23.2.6, conda-forge)
- EPI Suite: 공공 인터넷 서비스 엔드포인트
- SynthEx: Gemini API 제공자 인증·유료 서비스 가능성

---

## 13. 재현 지침

### 13.1 환경 준비

프로젝트 고정 환경 파일 `skill/synthesis-report/environments/evidence-pipeline-windows-cpu.lock.txt`를 설치해 증거 준비·후처리·검증 도구를 구성한다. 이 lock은 모든 모델 스택 자체를 담지 않는다. 각 모델은 별도 가상환경·잠금 파일을 사용한다.

### 13.2 입력 준비 (모델 미실행)

```powershell
python skill/synthesis-report/scripts/prepare_target.py --name Metoprolol --smiles 'COCCc1ccc(OCC(O)CNC(C)C)cc1'
```

이 명령은 RDKit 파싱·canonical SMILES·분자식·분자량 저장, `results/metoprolol/` 구조·2D 구조 그림·모델 manifest를 준비한다. 기존 raw 결과를 덮어쓰지 않는다.

### 13.3 AiZynthFinder (실제 경로 검색)

```powershell
.venv/aizynthfinder/Scripts/python.exe^
  skill/synthesis-report/scripts/run_aizynthfinder.py^
  --smiles 'COCCc1ccc(OCC(O)CNC(C)C)cc1'^
  --output results/metoprolol/raw/aizynth.json^
  --assets-dir .cache/model-assets/aizynthfinder^
  --iteration-limit 100 --time-limit 120^
  --timeout-grace 30 --max-transforms 6
```

자산 디렉터리와 가중치는 별도로 확보해야 한다. 실제 Metoprolol 경로 결과는 `results/candidate_screening/metoprolol/aizynthfinder.json`에 있다.

### 13.4 ASKCOS (실제 조건 추론)

```powershell
wsl -d Ubuntu-24.04 -- bash -lc 'cd /mnt/c/Users/<user>/AI_Synthesis_Final_Project ; \
bash skill/synthesis-report/scripts/run_askcos_cpu_smoke.sh \
skill/synthesis-report/inputs/askcos_metoprolol_step2_fp.json \
metoprolol_step2'
```

```powershell
wsl -d Ubuntu-24.04 -- bash -lc 'cd /mnt/c/Users/<user>/AI_Synthesis_Final_Project ; \
bash skill/synthesis-report/scripts/run_askcos_cpu_smoke.sh \
skill/synthesis-report/inputs/askcos_metoprolol_step3_fp.json \
metoprolol_step3'
```

Docker 이미지·가중치는 로컬에 있어야 하며 Git에 없다. 이미 완료된 Metoprolol 2건 추론 결과는 다시 실행하지 않고 `results/model_smoke_tests/askcos/`에서 읽는다.〔근거: askcos_context_recommender〕

### 13.5 Parrot (실제 조건 순위)

```powershell
wsl -d Ubuntu-24.04 -- bash -lc 'cd /mnt/c/Users/<user>/AI_Synthesis_Final_Project ; \
source <parrot-env>/bin/activate ; \
python skill/synthesis-report/scripts/run_parrot_cpu.py \
--input <reviewed-reaction.txt> \
--output results/metoprolol/raw/parrot.csv \
--timeout 1800 --workers 1 --batch-size 1'
```

화학 검토된 반응 SMILES 입력이 필요하며, Parrot 조건 설정은 온도 예측을 비활성화한다. 두 반응(Metoprolol glycidylation 및 epoxide opening)에 대한 결과는 `results/candidate_screening/parrot_candidate_conditions_2026-12-15.csv`에 있다.〔근거: parrot〕

### 13.6 Yield-BERT / DRFP

target 경로 반응에는 적용하지 않는다. 별도 벤치마크 재현은 아래 명령이며 기존 출력을 덮어쓰지 않는다:

```powershell
.venv/yieldbert/Scripts/python.exe skill/synthesis-report/scripts/run_yieldbert.py --output results/yieldbert_reference_dataset/heldout_metrics_repeat.json
```

```powershell
.venv/drfp/Scripts/python.exe skill/synthesis-report/scripts/run_drfp_yield.py --output results/drfp_reference_dataset/heldout_metrics_repeat.json
```

### 13.7 EPI Suite (공공 서비스)

```powershell
python skill/synthesis-report/scripts/run_epi_suite_batch.py^
  --input skill/synthesis-report/inputs/epi_suite_route_materials.csv^
  --output-dir results/epi_suite_route_materials^
  --timeout 60 --retries 2
```

```powershell
python skill/synthesis-report/scripts/validate_epi_batch.py^
  --input skill/synthesis-report/inputs/epi_suite_route_materials.csv^
  --output-dir results/epi_suite_route_materials
```

### 13.8 RDKit/FreeSASA 정적 SASA proxy

```powershell
.venv/repro-pipeline/Scripts/python.exe skill/synthesis-report/scripts/analyze_reactive_site_accessibility.py
```

기존 MOPAC `.out` 파일과 좌표를 사용하며 MOPAC를 재실행하지 않는다. 비어있지 않은 기존 출력 폴더를 덮어쓰지 않는다.

### 13.9 최종 보고서 파이프라인 (Solar Pro 4 생성 후)

Solar Pro 4가 `report/metoprolol_final.md`를 작성한 뒤, 프로젝트 루트에서:

```powershell
.venv\report-docx\Scripts\python.exe^
  skill\synthesis-report\scripts\finalize_report.py^
  --report report/metoprolol_final.md^
  --dir results/metoprolol^
  --evidence-manifest skill\synthesis-report\inputs\solar_report_evidence_manifest.json^
  --docx report/metoprolol_final.docx^
  --pdf report/metoprolol_final.pdf^
  --max-pages 20 --edge-timeout 120^
  --settle-timeout 15 --overwrite-derived
```

이 통합 finalizer는 내용 감사·숫자 감사·DOCX 변환·Edge PDF 렌더링·패키지/실제 쪽수 검증을 순서대로 실행한다. Markdown이 존재하고 비어있지 않을 때만 실행하며, 두 감사 중 하나라도 실패하면 Solar가 인용된 근거를 확인해 자신의 초안만 수정한 뒤 같은 세션에서 다시 실행한다. PDF 페이지 수가 실제로 20 이하임을 확인하기 전까지 20쪽 요건 통과를 주장하지 않는다.

---

## 14. 결론

Metoprolol 자유 염기(C₁₅H₂₅NO₃, 267.369 g/mol)에 대해 실제 AI 모델 실행 결과와 특허 문헌값을 구분해서 정리했다.〔근거: target_input, model_versions, patent〕

**합성 경로**는 AiZynthFinder 4.4.1 CPU 검색으로 3단계 상위 경로를 얻었고, 상위 경로는 4개 전구체 모두 스톡 표시, 경로 상태 점수 0.98655, 반응 분류 Unrecognized였다. 점수는 수율이 아니며 분류 Unrecognized는 경로 유효성을 결정하지 않는다. R3 분기(epichlorohydrin ← allyl chloride + 3-chloroperoxybenzoic acid)는 검증되지 않은 모델 가설로 표시한다.〔근거: aizynthfinder, stage_crosswalk, chemical_identity_registry〕

**반응 조건**은 ASKCOS와 Parrot 각각 2건의 실제 CPU 추론으로 얻었다. Glycidylation(F1)에서는 물/NaOH 기반 조건이 양쪽 모델에서 상위권에 등장했고, 이는 특허 US6252113B1의 수성 NaOH 환경과 질적으로 부합한다. Epoxide opening(F2)에서는 Parrot이 isopropanol을 최상위 용매로 제시해 특허의 isopropanol 환류 사용과 일치한다. ASKCOS·Parrot 점수는 조건 순위 지표이며 수율이 아니다.〔근거: askcos_context_recommender, parrot, patent〕

**수율**은 Yield-BERT·DRFP 모두 Metoprolol 경로 반응에 적용 불가/inapplicable으로 판정했다. 사용 가능한 Buchwald–Hartwig HTE 체크포인트와 AZ 벤치마크는 별도 데이터셋 결과이며 Metoprolol 예측이 아니다. 실제 실험 수율은 특허 US6252113B1의 문헌값으로만 제시한다: glycidyl ether 중간체 이론 수율 약 80%·GC 순도 98%, metoprolol base 이론 수율 약 95%·순도 96%.〔근거: yield_bert, drfp, patent〕

**물성**은 EPI Suite 추정(Metoprolol MP 116.15°C, BP 362.44°C)과 MOPAC PM7 기술자(5종 종), Discovery Studio 3D 시각화(Ball and stick, CPK), RDKit/FreeSASA 정적 SASA proxy로 보조 정보를 얻었다. EPI는 측정값이 아니며 일부 물질에서 큰 편차를 보이므로 조건·공정 결정용으로 신뢰하지 않는다. MOPAC 값은 고립 분자 기술자이며 반응 에너지·수율이 아니다. Discovery Studio 이미지는 시각화이며, RDKit/FreeSASA는 단일 conformer 표면 노출 proxy로 반응 접근성 예측이 아니다.〔근거: epi_suite_mpbpwin, mopac_pm7, discovery_studio_visualizer, rdkit_reactive_site_sasa_proxy〕

**SynthEx 라이브 Metoprolol 추론은 실행하지 않았으며**, 공식 오프라인 데모는 시뮬레이션으로 대상 추론으로 간주하지 않는다. 이 구분은 본 보고서에서 명시적으로 진술한다.〔근거: model_versions, synthex_demo_2026-12-15〕

**재현**은 모델별 별도 환경·자산·인증이 필요하며, GitHub clone만으로 전체 6모델 추론을 빈 환경에서 재현할 수는 없다. 현재 증거로 가능한 범위는 AiZynthFinder·ASKCOS·Parrot의 실제 Metoprolol 결과, 특허 확인, MOPAC·EPI Suite·Discovery Studio·RDKit/FreeSASA 보조 분석이다.〔근거: model_versions, additional_analyses_and_harness_review_2026-12-16〕

---

## 참고 자료 및 파일 색인

| 구분 | 경로 |
|---|---|
| 대상 입력 | `results/metoprolol/input.json` |
| 모델 버전·상태 | `results/metoprolol/model_versions.json` |
| 증거 색인 | `results/metoprolol/normalized/evidence_index.json` |
| 화학 신원 레지스트리 | `skill/synthesis-report/inputs/chemical_identity_registry.json` |
| 단계 crosswalk | `skill/synthesis-report/inputs/reaction_stage_crosswalk.json` |
| AiZynthFinder 실제 출력 | `results/candidate_screening/metoprolol/aizynthfinder.json`, `aizynthfinder_status.json` |
| ASKCOS 실제 응답 | `results/model_smoke_tests/askcos/metoprolol_step2_response_20261215_145218_14390.json`, `metoprolol_step3_response_20261215_145306_14911.json` 및 상태 파일 |
| Parrot 실제 순위 | `results/candidate_screening/parrot_candidate_conditions_2026-12-15.csv` |
| 특허 문헌 | [US6252113B1](https://patents.google.com/patent/US6252113B1/en), [US20090247642A1](https://patents.google.com/patent/US20090247642A1/en) |
| Yield-BERT 별도 벤치마크 | `results/yieldbert_reference_dataset/heldout_metrics.json` |
| DRFP 별도 벤치마크 | `results/drfp_reference_dataset/heldout_metrics.json` |
| MOPAC 요약 | `results/mopac_metoprolol/summary.json` |
| EPI Suite Metoprolol | `results/epi_suite_metoprolol/raw_response.json`, `metadata.json`, `service_info.json` |
| EPI Suite 경로 물질 배치 | `results/epi_suite_route_materials/analysis.md`, `comparison.csv` |
| Discovery Studio 분석 | `results/metoprolol/discovery_studio_visualizer_analysis.md` |
| RDKit/FreeSASA SASA proxy | `results/metoprolol/reactive_site_accessibility/analysis.json`, `site_sasa.csv` |
| 모델·특허 조건 비교 | `report/metoprolol_model_patent_comparison_2026-12-16.md` |
| 채점 기준 자체 감사 | `report/score_coverage_audit_2026-12-16.md` |
| 추가 분석·하네스 검토 | `report/additional_analyses_and_harness_review_2026-12-16.md` |
| 최종 준비도 감사 | `report/final_skill_readiness_audit_2026-12-16.md` |
| 제출 파일 색인 | `report/submission_file_index_2026-12-16.md` |
| 하네스 재현·보고서 계획 | `report/harness_reproducibility_and_final_report_plan_2026-12-16.md` |
| 실패·상태 기록 | `results/metoprolol/failures.md` |
| 그림 — 구조 | `results/metoprolol/figures/structure.png` |
| 그림 — 두 단계 경로 | `results/candidate_screening/figures/metoprolol_two_step_route.png` |
| 그림 — MOPAC 기술자 | `results/candidate_screening/figures/mopac_pm7_descriptors.png` |
| 그림 — MOPAC 3D | `results/metoprolol/figures/metoprolol_mopac_pm7_3d.png` |
| 그림 — Discovery Studio Ball and stick (보고용) | `results/metoprolol/figures/metoprolol_DS_ball_stick_report.png` |
| 그림 — Discovery Studio CPK (보고용) | `results/metoprolol/figures/metoprolol_DS_CPK_report.png` |
| canonical Skill | `skill/synthesis-report/SKILL.md` |

evidence alias 색인: `target_input` → `results/metoprolol/input.json`; `model_versions` → `results/metoprolol/model_versions.json`; `aizynthfinder` → `results/candidate_screening/metoprolol/aizynthfinder.json`; `askcos_context_recommender` → `results/model_smoke_tests/askcos/`; `parrot` → `results/candidate_screening/parrot_candidate_conditions_2026-12-15.csv`; `yield_bert` → `results/yieldbert_reference_dataset/heldout_metrics.json`; `drfp` → `results/drfp_reference_dataset/heldout_metrics.json`; `patent` → US6252113B1; `mopac_pm7` → `results/mopac_metoprolol/summary.json`; `epi_suite_mpbpwin` → `results/epi_suite_metoprolol/`; `discovery_studio_visualizer` → `results/metoprolol/discovery_studio_visualizer_analysis.md`; `rdkit_reactive_site_sasa_proxy` → `results/metoprolol/reactive_site_accessibility/`; `stage_crosswalk` → `skill/synthesis-report/inputs/reaction_stage_crosswalk.json`; `chemical_identity_registry` → `skill/synthesis-report/inputs/chemical_identity_registry.json`; `synthex_demo_2026-12-15` → `logs/synthex_demo_2026-12-15.md`; `solar_reasoning_comparison_2026-12-16` → `report/solar_reasoning_comparison_2026-12-16.md`; `additional_analyses_and_harness_review_2026-12-16` → `report/additional_analyses_and_harness_review_2026-12-16.md`; `opencode` → `model_versions.json` 내 opencode 항목.
