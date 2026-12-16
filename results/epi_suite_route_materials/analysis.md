# Metoprolol 경로 구성 물질의 EPI Suite 추정 및 문헌 대조

## 수행 범위

2026-12-16에 EPI Suite Web beta public endpoint `/api/submit`의 `physicalProperties` 모듈로 핵심 반응물, glycidyl ether 중간체, 특허 용매, 모델 대체 용매 7종을 요청했다. 각 입력의 raw JSON, 응답 헤더, timestamp, response SHA-256은 이 폴더에 보존했다. `comparison.csv`는 선택 MP/BP 추정과 API가 반환한 experimental fields를 나란히 저장한다. 모든 HTTP status가 200이고 `validate_epi_batch.py`의 데이터 identity/hash/schema 점검 7건이 통과했다. 이 validator는 화학적 정확도를 판정하지 않는다.

| 물질 | EPI MP estimate (°C) | 측정/규격 MP (°C) | EPI BP estimate (°C, normal) | 측정/규격 BP (°C) | 대조 해석 |
|---|---:|---:|---:|---:|---|
| 4-(2-methoxyethyl)phenol | 47.05 | TCI 41–45; reference 42 | 248.39 | TCI 125 °C at 3 mmHg | MP는 비슷한 범위. BP는 압력 기준이 달라 직접 비교할 상압 측정값이 확인되지 않음 |
| Epichlorohydrin | −58.39 | Canada assessment −57.2 to −57.26 | 123.37 | NIST 389.2–390 K (116.05–116.85) | MP는 문헌범위에 가깝고 BP는 약 6.5–7.3 °C 높음 |
| 4-(2-methoxyethyl)phenyl glycidyl ether | 67.46 | 미확인 | 289.15 | 미확인 | 특허가 ≤190 °C, ≤20 mmHg로 증류했다고 하지만 정상 BP 측정이 아님 |
| Isopropylamine | −83.69 | NIST 171.95 K (−101.20) | 47.27 | NIST 306±2 K (32.85±2) | 각각 약 +17.5 °C, +14.4 °C 차이 |
| Isopropanol | −89.16 | NIST 185.75 K (−87.40) | 66.97 | NIST 355.5±0.4 K (82.35±0.4) | 약 −1.8 °C, −15.4 °C 차이 |
| Water | 146.26 | 약 0 °C at standard pressure | 439.86 | NIST 373.17±0.04 K (100.02±0.04) | MP/BP 모두 물리적으로 명백한 outlier |
| Methanol | −101.00 | NIST 176±1 K (−97.15±1) | 39.35 | NIST 337.8±0.3 K (64.65±0.3) | 약 −3.9 °C, −25.3 °C 차이 |

EPI Suite API 응답의 `experimentalValues`는 일곱 물질 모두 비어 있었다. 위 실험값은 EPI의 데이터가 아니다. TCI 값은 공급자 규격/reference이며 peer-reviewed primary measurement로 부르지 않는다. Epichlorohydrin은 정부 평가와 NIST 편찬값을 사용했다. Metoprolol neutral free base의 동일 solid form/압력 조건에서 검증할 수 있는 실측 MP/BP를 이 확인에서 채택하지 못했다. 소금, hydrate, solvate, polymorph 값은 neutral input과 비교하지 않았다.

## 상/온도 및 공정 조건과의 관계

- 특허 1단계는 4-(2-methoxyethyl)phenol, epichlorohydrin, 물을 약 50 °C에서 합친 뒤 50% NaOH를 3시간 투입하며 약 60 °C까지 올리고, 약 60 °C에서 1시간 더 교반한다. 순물질 phenol의 reported MP 41–45 °C는 실온에서 고체이지만 이 반응 온도 범위에서는 MP보다 높다. 반응 혼합물의 용해·상거동을 순물질 MP만으로 단정하지 않는다. Epichlorohydrin의 약 −57 °C MP와 약 116 °C BP에 따르면 50–60 °C에서 액체로 존재할 수 있으며, 물은 aqueous NaOH 매질이다.
- 특허는 glycidyl ether 중간체를 ≤190 °C 및 ≤20 mmHg에서 증류해 수집한다고 보고한다. EPI normal-BP estimate 289.15 °C는 해당 저압 분별을 설계하거나 실측 BP로 대체할 수 없다. 동일 중간체의 측정 MP/BP는 미확인이다.
- 2단계는 isopropylamine 3–6 당량과 isopropanol을 환류 2–5시간 사용한다. 순수 isopropanol NIST normal BP는 약 82.35 °C이지만 실제 혼합물의 환류 온도는 달라질 수 있다. 특허의 반응 온도로 이를 그대로 기입하지 않는다. Isopropylamine normal BP 약 32.85 °C는 휘발성 관련 참고자료일 뿐, 공정 안전·밀폐/vent 설계를 이 표로부터 정하지 않는다.
- Parrot는 temperature prediction을 비활성화했으며 ASKCOS 원시 temperature의 단위도 확인되지 않았다. 따라서 ASKCOS의 raw `56.46`을 섭씨로 환산해 isopropanol BP와 비교하지 않는다.
- Methanol은 ASKCOS/Parrot 후보 중 하나이지 특허 용매가 아니다. 물성 BP/MP만으로 isopropanol을 대체할 조건으로 권장할 수 없다.
- 특허 work-up은 농축, water/isobutyl methyl ketone 분배, 산성화 pH 4–6, 상분리, 염기성화 pH 13, 유기층 농축(≤80 °C), acetone 재용해와 여과를 기록한다. 이 조작들은 특허에서 온 것이다. EPI 추정이 이 조건을 검증한 것은 아니다.

특허 원문: [US6252113B1 working example and claims](https://patents.google.com/patent/US6252113B1/en). EPA 도구 범위: [EPI Suite](https://www.epa.gov/tsca-screening-tools/epi-suitetm-estimation-program-interface).

## 해석 결론

이 batch는 “요청이 성공하면 값이 모두 타당한가?”를 분명히 구분해 준다. Isopropanol MP는 문헌에 가깝고 epichlorohydrin MP도 가깝지만 BP는 다소 높다. Isopropylamine, methanol BP와 물 MP/BP는 큰 오차다. 그러므로 EPI Suite는 이 경로에서 저분자 용매·아민의 phase/bp 의사결정 도구로 신뢰할 수 없다. 사용 가능한 측정 데이터가 우선이며, EPI 값은 출처와 경고를 보존한 screening output으로만 제시한다.
