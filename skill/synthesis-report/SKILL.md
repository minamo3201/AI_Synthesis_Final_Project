---
name: synthesis-report
description: Use when the user asks for the skill-folder instructions, synthesis-route analysis, reaction conditions, yield applicability, or the final evidence-based report. If no compound is named, use the current target in the evidence manifest (Metoprolol); an explicit compound name overrides it.
---

# 목적

## 최소 프롬프트 및 기본 대상

OpenCode 프로젝트 설정은 `./skill`을 Skill source로 등록한다. 사용자가 “skill/ 폴더의 지침에 따라 최종 보고서를 작성해 줘.”처럼 Skill 이름과 물질명을 생략해도 이 Skill을 선택하고, `inputs/solar_report_evidence_manifest.json`의 target을 기본 대상으로 사용한다(현재 Metoprolol). 다른 물질명이 명시되면 해당 물질을 대상으로 새 입력/근거를 준비하고 기존 Metoprolol 결과를 재사용하지 않는다. 이 기본값은 프로젝트의 현재 대상에 대한 편의 설정이며, Skill의 다른 물질 처리 범용성을 없애지 않는다.

이 Skill은 AI 신약 유기합성학 기말 프로젝트의 재현 가능한 실행 절차와 보고 규칙이다. 실제 모델 출력, 입력, 버전, 체크포인트, 실행 환경을 추적한다. 교수님 예시 결과나 외부 논문의 수치를 이 프로젝트에서 새로 실행한 결과처럼 쓰지 않는다.

# 입력

필수 입력:

| 항목 | 설명 |
|---|---|
| 물질명 | 가능하면 일반명과 영문명을 함께 기록한다. |
| SMILES | RDKit으로 파싱하고 입력 이름과 구조가 일치하는지 확인한다. |

선택 입력: 비교 목적, 이미 알고 있는 반응 단계, 제외할 시약 또는 공급 제한. 입력 구조가 파싱되지 않거나 물질명과 구조가 일치하지 않으면 분석을 진행하지 말고 `results/<slug>/failures.md`에 기록한다.

## 반응물 이름과 구조 확인

- 모든 대상·주요 전구체·시약·중간체의 이름과 SMILES를 같은 표 행에 짝지어 표시한다. RDKit canonicalization만으로 이름을 증명했다고 하지 말고, 공식 원자료/특허/공신력 있는 화학 레코드와 원자 연결 및 작용기를 확인한다. source의 이름·SMILES가 불일치하면 임의로 고쳐 쓰지 말고 `failures.md`에 불일치와 확인된 원문을 기록한다.
- `inputs/chemical_identity_registry.json`은 알려진 종의 정적 교차 검사 목록이다. `validate_report_content.py`가 필수 이름-SMILES 행과 알려진 잘못된 이름을 검사한다. registry 통과가 일반적인 화학 이름의 진위를 자동 증명하지는 않으므로 새 이름은 사람이 구조와 authoritative source를 검토한다.
- 모델의 atom-mapped 반응과 반응 방향을 확인해 전구체 생성 단계가 화학적으로 무엇을 하는지 구분한다. 반응 template 분류가 `Unrecognized`면 생성물·시약 identity 및 반응 유형을 별도로 검토하고, 미확인인 경우 이름을 추정하지 않는다.
- 예: `O=C(OO)c1cccc(Cl)c1`은 3-chloroperoxybenzoic acid 구조와 부합한다. 이를 chloroacetic acid peroxide라고 부르지 않는다. 이름은 모델 텍스트보다 확인된 구조와 원자료를 따른다.

## 경로 방향 및 단계 번호

- AiZynthFinder는 제품에서 출발물질 쪽으로 펼치는 **역합성**이다. 해당 결과 노드는 `R1`, `R2`, `R3`처럼 R 접두사를 붙이고 대상에 가까운 역합성 단계부터 일관되게 표기한다.
- 특허/문헌 공정은 출발물질에서 제품으로 진행하는 **순방향 합성**이며 `F1`, `F2`로 별도 표기한다. `R1`과 `F1`은 서로 다른 번호 체계다. 표와 본문에서 이를 같은 “Step 1”로 혼합하지 않는다.
- 현재 경로의 crosswalk는 `inputs/reaction_stage_crosswalk.json`에 있다: AiZynth `R1→F2`, `R2→F1`, `R3→특허 단계 없음`; ASKCOS/Parrot Step 2→F1, Step 3→F2; 특허 Step 1→F1, Step 2→F2. 보고서에 이 mapping을 문장이나 표로 명시한다.
- 모델이 제안한 epichlorohydrin 선행 제조 분기(예: allyl chloride 포함)는 독립된 원문/실험 근거가 없으면 “검증되지 않은 모델 가설”로 표시한다. 실제 검증된 합성 경로/실험 결과라고 제시하지 않는다. 특허가 epichlorohydrin을 출발 원료로 직접 투입한 사실과 구별한다.

# 결과 폴더

분석 대상별 산출물은 `results/<slug>/` 아래에 둔다.

```text
input.json                 검증된 물질명과 SMILES
model_versions.json        저장소 커밋, 환경, 가중치/데이터 해시, 실행 상태
raw/                       변경하지 않은 모델 원본 출력
normalized/                파싱·정규화한 결과와 적용 가능성 판정
tables/                    비교표와 수치 요약
figures/                   구조도, 경로도, 성능 그림
failures.md                실패, 미실행, 원인, 해결 시도
```

가중치, 학습 자료, 외부 저장소, 가상환경, API 키는 이 결과 폴더나 Git 추적 영역에 복사하지 않는다. 결과 폴더에는 제출에 필요한 파생 출력만 둔다.

# 실행 순서

## 범용 입력 준비

현재 프로젝트 최종 분석 대상은 사용자가 확인한 Metoprolol이다. 다른 물질 입력을 받을 때는 선택된 target을 임의 변경하지 말고 별도 새 작업으로 다룬다.

Python 3.12 환경에 `skill/synthesis-report/environments/evidence-pipeline-windows-cpu.lock.txt`를 설치한 후 실행한다.

```powershell
python skill/synthesis-report/scripts/prepare_target.py --name Aspirin --smiles 'CC(=O)Oc1ccccc1C(=O)O'
```

`prepare_target.py`는 RDKit으로 SMILES를 파싱하고 canonical SMILES·분자식·분자량을 저장하며 `results/<slug>/` 구조, 2D 구조 그림, 6개 모델 버전/미실행 manifest를 준비한다. 이 명령은 모델을 실행하지 않는다. manifest의 모델 상태는 실제 실행 후 근거 파일과 함께 갱신한다. 기존 폴더를 덮어쓰지 않으며 `--overwrite-input`은 input/manifest/structure만 교체하고 raw 결과에는 손대지 않는다. 출력 경로는 저장소의 `results/` 내부로 제한한다.

Metoprolol 통합 결과는 `results/metoprolol/normalized/evidence_index.json`에서 원본 실행 파일 경로로 연결한다. 파일을 중복 복사하거나 원본을 편집하지 않는다. `build_metoprolol_evidence.py`는 Metoprolol evidence 전용이며 다른 물질의 분석기로 가장하지 않는다. 각 모델은 전용 runner를 해당 입력과 학습 범위에 맞게 실행한다. ASKCOS/Parrot 조건 추천은 반응 SMILES가 검토된 반응에만 적용한다.

1. 입력 SMILES를 RDKit으로 파싱하고 canonical SMILES 및 입력 검증 결과를 저장한다.
2. `models/`의 공식 저장소 URL, 브랜치, 커밋을 확인한다. 각 모델의 전용 가상환경과 버전 잠금 파일을 사용한다.
3. 모델 실행 전 가중치·데이터의 공식 출처, 파일 크기, 해시를 확인한다. 실행 때마다 실제 명령, 날짜, 환경, 입력 파일, 출력 파일, 종료 상태를 로그에 남긴다.
4. 합성 경로 모델은 AiZynthFinder와 SynthEx를 별도로 실행한다. 후보 경로, 사용된 정책, stock, 검색 설정 및 원본 출력 파일을 보존한다.
5. 합성 조건 모델은 ASKCOS context recommender와 Parrot의 원본 결과를 각각 보존한다. 추천 점수·순위는 반응 조건의 품질 점수이며 수율이 아니다.
6. 수율 모델은 실제 반응 SMILES와 반응물·시약·생성물 정보를 사용한다. 모델 학습 범위와 반응 유형이 맞는지 판정하기 전에는 결과를 유효 수율로 제시하지 않는다.
7. raw 결과를 직접 수정하지 않는다. `normalized/`에 스키마, 단위, 누락값, 적용 가능성, 계산 방법을 기록하고 원본과 연결한다.
8. 그림과 표는 이 프로젝트의 실제 실행 결과에서 생성한다. 그림 캡션에 데이터 분할·모델·평가 기준을 표시한다.
9. 수치 검증 스크립트로 표·그림·본문에 쓰인 값이 결과 파일과 일치하는지 확인한다.
10. 재현 지침, 모델 한계, 실패 원인, 추가 분석 결과를 정리한다. 제출 보고서는 최대 20쪽으로 제한한다.

# 모델 및 적용 범위

| 역할 | 공식 저장소 | 주의 사항 |
|---|---|---|
| 합성 경로 | https://github.com/MolecularAI/aizynthfinder | 검색 경로는 stock과 정책 가중치, 검색 설정에 따라 달라진다. |
| 합성 경로 | https://github.com/schwallergroup/synthex/tree/submission | API 기반 실행 및 비용·자격 증명이 필요한지 확인한다. 승인 없이 유료 API를 사용하지 않는다. |
| 합성 조건 | https://gitlab.com/mlpds_mit/askcosv2/context_recommender | 조건 추천 결과와 순위를 실험 수율로 해석하지 않는다. |
| 합성 조건 | https://github.com/wangxr0526/Parrot | 저장소 설정의 학습 데이터 범위와 출력 형식을 기록한다. |
| 수율 | https://github.com/rxn4chemistry/rxn_yields | 현재 확보된 Yield-BERT checkpoint는 Buchwald–Hartwig HTE에 해당한다. 범위를 벗어난 반응은 적용 불가 또는 진단값으로 표시한다. |
| 수율 특성 표현 | https://github.com/reymond-group/drfp | DRFP는 반응 fingerprint 표현이다. fingerprint 또는 모델 점수 자체를 수율로 부르지 않는다. |

보고서 모델 출처 표는 `results/metoprolol/model_versions.json`에서 각 모델의 정확한 공식 URL, branch, full commit SHA 및 기록된 package/model version을 가져온다. 별도 release/package version이 확인되지 않으면 그 사실을 명시하고 commit을 재현 식별자로 쓴다. 공식 URL·버전 상태·commit 중 하나라도 빠지면 불완전하다.

`check_numbers.py`용 evidence alias는 `results/metoprolol/normalized/evidence_index.json`의 모델/분석 ID와 checker가 등록한 `patent`, `reasoning_comparison`, `report_generation`, `stage_crosswalk`, `model_versions`, `target_input`이다. 수치 주장 행에는 예를 들어 `〔근거: askcos_context_recommender, patent〕`처럼 실제 사용한 alias를 적는다. Checker는 인용된 원본만 수치 근거 후보로 삼고 단위·측정 의미·화학종·단계 맥락을 비교한다. 같은 값이 다른 분자/단계에서 발견돼도 통과하지 않는다. 인용 없는 수치, 알 수 없는 alias, 반올림으로도 원천값을 찾을 수 없는 값은 실패다.

### Yield inference boundary

The checked-in `run_yieldbert.py` reproduces the official Buchwald–Hartwig held-out benchmark only; it does not accept arbitrary route reactions. Do not run the benchmark adapter and relabel its metrics as a target prediction. The checked-in `run_drfp_yield.py --reaction <reaction-smiles>` can produce diagnostic values from the bundled AZ training split, but the result is not an applicable Metoprolol yield unless reaction class and input components are shown to match that training scope. For the current route, both target yield statuses remain `not_run` / `inapplicable`.

각 실행마다 공식 URL, 브랜치, 전체 커밋 ID, 패키지 버전, Python/OS, 장치, 입력 형식, 출력 형식, 가중치·데이터 식별자와 SHA-256, 실제 실행 상태를 `model_versions.json`에 기록한다.

실행 상태는 `success`, `prediction_failed`, `dependency_missing`, `asset_missing`, `not_run` 중 하나로 표시하고, 예측 실패와 미실행을 구분한다. 오류가 나면 최초 오류 메시지, 원인 조사, 수정 또는 대안, 재실행 결과를 `failures.md` 및 `logs/`에 남긴다.

# 수율 해석 규칙

- 모델 원시 출력, 정규화 점수, 예측 수율, 실험 수율을 서로 구별한다.
- Yield-BERT는 출력 정규화와 역변환에 학습 분할의 평균·표준편차가 필요할 수 있다. 역변환 방식과 클리핑 여부를 기록한다.
- 수율은 퍼센트와 퍼센트포인트 오차를 구분해 쓴다.
- 모델이 학습한 반응 유형, 실험 규모, 데이터 분포와 입력 반응이 맞지 않으면 수치를 유효한 수율로 제시하지 않는다.
- 평균 기준선 등 비교 기준을 함께 계산하고 표본 수, 분할 방법, MAE/R² 등 지표 정의를 밝힌다.
- 후보 경로의 조건 모델 순위나 AiZynthFinder 경로 점수를 수율 예측값처럼 사용하지 않는다.

# 보고서 생성

보고서에는 물질 선정 근거, 이름-SMILES 확인 표, 구조 그림, 모델·버전·환경, 입력과 실행 방식, 별도 접두사의 역합성/순방향 단계, 단계별 조건, 적용 가능한 수율, 결과 비교, 한계·실패, 재현 절차를 포함한다. 여섯 모델 각각에 클릭 가능한 공식 URL, branch, full commit SHA, 기록된 package/model version 또는 버전 미확인 설명, 실행 환경·방법·결과 상태를 기재한다. 모든 수치 사실 문장과 표 행에는 `〔근거: <evidence-index alias>〕`를 붙인다. 특허/물성 비교에는 직접 원문 링크를 붙이고 실측·estimate·vendor/compiled reference를 구분한다. 현재 artifact와 status manifest를 다시 읽어 작성하고 과거 preflight 상태 문장을 복사하지 않는다. 그림은 읽기 쉬운 크기로 넣고 본문에서 설명한다.

최종 DOCX/PDF 문장은 Solar Pro 4가 이 Skill과 검증된 프로젝트 자료를 읽고 생성해야 한다. Solar Pro 4를 사용할 수 없거나 사용 한도에 도달하면 호출하지 말고 보고서 생성 직전까지 준비한다. 사람이 최종 문장을 직접 편집하지 않는다. 수정이 필요하면 이 Skill 또는 근거 자료를 개선한 뒤 Solar Pro 4로 다시 생성한다. 사용 전 사용자 확인을 받는다.

기존 Solar 산출물이 있으면 재생성 전에 Markdown/DOCX/PDF를 `report/archive/<audit-date>/`로 바이트 단위 보존하고 SHA-256 manifest를 남긴다. archive는 HACL 수정 전후 비교 자료이며 과학적 근거나 최신 실행 상태로 사용하지 않는다. 유효한 분석과 그림은 원본 evidence에서 다시 검증해 유지한다. 기존 DOCX/PDF를 교체할 때는 `finalize_report.py --overwrite-derived`를 사용하고, Markdown은 Solar Pro 4가 작성한다.

DOCX is created with `scripts/md_to_docx.py`. The installed Microsoft Edge headless renderer is the current no-install PDF path. `finalize_report.py` runs content/evidence checks, DOCX conversion, Edge PDF rendering and `validate_report_package.py` in order. The validator checks DOCX integrity, visuals/tables and the actual rendered PDF page count. Edge passed multipage fixtures and the validator rejected a 21-page fixture. For each newly generated report, render and validate that report's actual PDF; fixture results do not substitute for it.

EPI Suite Web beta 결과의 파일 identity/metadata만 확인할 때는 `scripts/validate_epi_result.py`를 실행한다. 이 도구는 원본 응답 해시, structured estimate, HTTP 상태 및 degraded 서비스 주의가 metadata와 일치하는지만 확인하며 MPBPWIN의 과학적 정확도를 검증하지 않는다.

EPI Suite로 핵심 반응물·중간체·용매를 요청할 때는 `inputs/epi_suite_route_materials.csv`처럼 `name,role,smiles` 열을 가진 CSV를 준비하고 실행한다.

```powershell
python skill/synthesis-report/scripts/run_epi_suite_batch.py --input skill/synthesis-report/inputs/epi_suite_route_materials.csv --output-dir results/epi_suite_route_materials --timeout 60 --retries 2
python skill/synthesis-report/scripts/validate_epi_batch.py --input skill/synthesis-report/inputs/epi_suite_route_materials.csv --output-dir results/epi_suite_route_materials
```

요청별 원시응답·헤더·SHA-256·structured metadata를 보존한다. `experimentalValues`가 비어 있으면 추정값만 반환한 것이다. HTTP 성공은 물성 정확도를 뜻하지 않는다. 실측값을 찾으면 물질 동일성, 염/고체형, 압력, 측정법을 맞춰 대조하고, 대조값을 못 찾으면 `미확인`으로 쓴다. MP/BP 추정은 단독으로 상태 판정, 용매 선택, 공정온도 또는 정제법 결정에 사용하지 않는다.

## 최종 보고서 필수 절과 종료 점검

Solar Pro 4가 읽을 자료에는 최소한 다음 항목을 요구한다: 요약/대상과 선택 근거, 구조 이미지 및 SMILES, 단계별 합성 경로와 원료·중간체, 모델별 실제 결과·미실행·실패 표, 반응 조건과 단위/근거, 수율 적용성 및 특허 실험 수율, 모델/문헌 대조, 추가 분석, 한계·실패·외부 의존성, 재현 명령과 환경, 근거에 기반한 결론. 모든 수율 출처를 `실험 보고값`, `범위 내 모델 예측`, `범위 밖 진단/미실행` 중 하나로 구분한다.

보고서 생성 전에는 근거 manifest, model/checkpoint commit, 인용, 구조·경로·조건·추가분석 자료를 확인한다. 문안 작성 직전에 실제 파일과 상태 manifest를 다시 읽어 과거 preflight의 “아직 생성/렌더되지 않음” 문장을 복사하지 않는다. Solar Pro 4가 Markdown을 저장하고 존재·비어 있지 않은 UTF-8임을 확인한 뒤 `validate_report_content.py`와 `check_numbers.py`를 실행한다. 전자는 이름-SMILES 표, 금지 별칭, R/F 단계 구분, 미검증 epichlorohydrin 분기 표시, 공식 6개 URL/branch/commit, stale 상태, 코드 펜스와 줄별 명령을 검사한다. 숫자 checker는 manifest evidence index의 원본·분석·benchmark/property/patent 자료를 연결하고 모든 숫자 주장에 alias 인용을 요구한다. 수치가 어딘가 존재하는지만으로 통과시키지 않으며, 측정 의미·단위/미확인 상태·분자·반응 단계가 불일치하거나 모호하면 실패한다. 실패와 JSON audit을 보존하고 우회하지 않는다. DOCX와 실제 Edge PDF의 그림/표 및 쪽수≤20을 검증한다. 최종 문장은 Solar Pro 4가 작성하며 사람이 직접 편집하지 않는다. 오류는 Skill/근거/코드를 개선한 후 승인된 새 생성으로 해결한다.

# 추가 분석

가능한 경우 OpenCode, Pi, Feynman 등 하네스에서 같은 Skill 입력을 비교한다. MOPAC 계산, EPI Suite의 BP/MP 기반 상태 분석, Discovery Studio Visualizer의 3D 구조·반응물 접근성 분석은 설치·접근 가능성과 실제 실행 여부를 각각 확인한다. 실행하지 못한 도구는 결과를 만들지 말고 미실행 또는 접근 불가로 기록한다.

Discovery Studio의 Ball-and-stick/CPK 이미지는 구조 시각화 근거다. 이를 정량적인 반응물 접근성, 반응성, 속도 또는 선택성으로 해석하지 않는다. Visualizer의 `Structure > Solvent Accessibility`는 해당 버전에서 단백질 residue SAS를 대상으로 한다고 프로그램 설명이 명시하면 소분자 반응부위 지표로 사용하지 않는다. 현재 로컬 Metoprolol 자료는 `results/metoprolol/discovery_studio_visualizer_analysis.md`와 evidence index를 따른다. 해당 파일은 사용자 저장 이미지를 보존본 및 보고용 여백 crop으로 연결하고, 실제 DS 버전/실행 범위/제한을 구분한다.

선택적으로 기존 MOPAC 최적화 좌표가 있는 route species의 정적 표면 노출 proxy를 재현할 수 있다. 아래 runner는 MOPAC를 다시 실행하지 않고 원본 `.out` 해시와 좌표 원자 순서를 검사한 뒤 RDKit/FreeSASA로 단일 conformer의 per-site SASA를 계산한다. 출력은 RDKit 보조 지표이며 Discovery Studio 결과나 반응 접근성 예측값이 아니다. 원자 반지름, conformer, 용매/probe와 계산 범위를 명시하고 서로 다른 원자/물질의 site SASA로 반응성을 순위화하지 않는다. 기존 출력 폴더를 덮어쓰지 않는다.

```powershell
.venv/repro-pipeline/Scripts/python.exe skill/synthesis-report/scripts/analyze_reactive_site_accessibility.py
```

계산하지 않은 반응 궤적, 활성화 장벽, 반응물 간 충돌/approach score는 `미실행`으로 기록한다. 시각화, 구조기반 정성 검토, 단일 conformer의 정량 표면 노출 proxy를 별도 상태/문장으로 유지한다.

# 승인 및 보안 경계

User confirmation remains required for system changes, reboot, paid APIs/credentials, large file deletion and final report generation. Perform only individually approved Solar comparison calls; do not make other Solar API calls without authorization. Push only under explicit authorization and after the security scan. Preserve the data-mining project and professor ZIP.

# 현재 실제 벤치마크 결과 (2026-12-14)

- DRFP 공식 AZ split 0 held-out 결과: `results/drfp_reference_dataset/heldout_metrics.json`. 비교표와 MAE 그림은 같은 폴더에 있다. 이 벤치마크는 약물 경로별 수율 예측이 아니다.
- Yield-BERT 공식 `FullCV_01_split_2768` checkpoint를 사용해 Buchwald–Hartwig HTE held-out 1,188건을 CPU에서 실행했다. 결과는 `results/yieldbert_reference_dataset/heldout_metrics.json`, 그림은 `benchmark_prediction_scatter.png`다. MAE는 4.209542 percentage points, R²는 0.948237이며 checkpoint의 저장 평가 R² 0.948535는 참고값으로 별도 표시한다.
- 이 두 실행은 공식 데이터의 벤치마크다. 선택된 약물의 합성 결과로 전용하거나 재해석하지 않는다.

# 2026-12-16 추가 실행 기록

- ASKCOS context recommender source commit `d3422bf7681d6dd62abec214ac2ddbb319d6031f`를 기존 Docker image/weights로 WSL2 CPU에서 실행했다. `/health` 및 README input smoke, Metoprolol glycidylation, epoxide opening 각각의 inference 요청이 성공했고 각 응답은 top-10 조건 목록이다. 원본 request/response/status/hash는 `results/model_smoke_tests/askcos/`에 저장했다.
- ASKCOS Docker build에서 BuildKit이 `buildx` plugin 부재로 실패했다. project runner가 plugin을 확인해 legacy builder fallback을 선택하도록 수정했고, 이후 이미지 build와 API inference가 성공했다. Docker image/build/service/resource log는 `logs/askcos_docker_*.log`에 남아 있다. 빌드 중 일부 upstream pinned dependency incompatibility 경고가 있었고 service runtime에서 SciPy/NumPy warning도 보였다. 수정은 upstream clone이 아니라 project runner 한정이다.
- 두 Metoprolol 조건 입력은 `inputs/askcos_metoprolol_step2_fp.json`, `inputs/askcos_metoprolol_step3_fp.json`이다. 비교 표·그림·출력 해시 검증은 `scripts/build_metoprolol_evidence.py`를 사용한다. runner 실행 예: `python skill/synthesis-report/scripts/build_metoprolol_evidence.py` (프로젝트 AiZynthFinder Windows venv에는 RDKit/Matplotlib/Pillow가 준비되어 있음).
- ASKCOS 및 Parrot 점수는 조건 순위 지표이며 수율이 아니다. ASKCOS 응답 temperature/amount 단위는 API 원본에서 확인하지 못했으므로 unknown으로 기록하고 숫자에 단위를 추정하지 않는다.
- US6252113B1의 두 단계 실험 수율은 문헌값으로 별도 표기한다: 첫 glycidyl ether 중간체 theoretical yield 약 80%, GC purity 98%; metoprolol base theoretical yield 약 95%, purity 96%. 이는 model prediction이 아니다. 후보 반응의 DRFP/Yield-BERT 수율은 checkpoint/data 적용 범위가 맞지 않아 미실행/inapplicable이다.
- Additional analysis statuses and blockers are in `report/additional_analyses_and_harness_review_2026-12-16.md` and `report/score_coverage_audit_2026-12-16.md`. Metoprolol is user-confirmed. The four approved Solar reasoning comparison calls are recorded under `logs/solar_reasoning_comparison_2026-12-16/`; no final report has been generated.
- After final evidence preflight, Solar Pro 4 generates one Markdown report. Convert that same Markdown to DOCX and Edge-rendered PDF, validate the DOCX and actual PDF page count, and never manually edit final prose. Only the synthetic PDF fixtures have been rendered so far; the final report and PDF are not present.

# Solar Pro 4 final report entrypoint and evidence preflight

For the final report, OpenCode is configured with `./skill` in `opencode.jsonc`, and this Skill's description identifies requests about the skill folder or final report. The user may enter only `skill/ 폴더의 지침에 따라 최종 보고서를 작성해 줘.` without naming the Skill or target. Confirm that OpenCode has discovered this Skill before generation; if it has not, stop and fix local discovery rather than expanding the user's prompt. Do not ask for a long report prompt.

Before drafting, read `skill/synthesis-report/inputs/solar_report_evidence_manifest.json`, then run the read-only checker from the project root:

```powershell
.venv/repro-pipeline/Scripts/python.exe skill/synthesis-report/scripts/validate_report_inputs.py --output logs/report_input_audit_2026-12-16.json
```

Read the manifest's required files and the evidence paths listed in `results/metoprolol/normalized/evidence_index.json`. Read in this order: (1) `AGENTS.md` and this Skill; (2) target `input.json`, model versions and evidence index; (3) target-specific actual model outputs and run statuses; (4) patent comparison and source; (5) EPI estimates and measurement comparison; (6) MOPAC summary/figures, benchmark metrics, limitations and rubric audit; (7) the extracted professor example README only for format. Never treat the example as project output. Do not read or cite the Aspirin/Paracetamol smoke folders as Metoprolol evidence.

The report target must match `results/metoprolol/input.json`, `model_versions.json`, and the evidence-index target. The input checker fails on identity mismatch, missing required evidence, missing source commit/URL, or cross-target evidence references. It does not validate chemistry, model accuracy, or scientific claims. If it fails, stop and report the missing paths.

Label every item as one of: actual target inference, simulated/offline demo, separate benchmark, patent experimental result, or property estimate. AiZynthFinder search scores and ASKCOS/Parrot rank scores are not yields. SynthEx offline demo is not a live target inference. Yield-BERT/DRFP benchmark values are not Metoprolol predictions. Patent yields/purities are experimental patent values. EPI Suite values are estimates and must be distinguished from measured properties.

Draft exactly one complete Markdown report at `report/metoprolol_final.md`, with inline references to tracked figures and supporting evidence. Include target/SMILES, route and intermediates, conditions with unknown units marked unknown, patent results, model-status/applicability table, yield-scope discussion, additional analyses, limitations, external dependencies and reproducibility. Do not run any model, install anything, call APIs, or create a second report during this drafting pass. Do not run iterative Edit/QA model cycles.

After Solar Pro 4 writes the single draft, confirm it exists, is nonempty UTF-8, then run the integrated `finalize_report.py` from the project root. It first runs `validate_report_content.py`, then the manifest-aware semantic numeric checker, then DOCX conversion, Edge PDF rendering, and package/page-count validation. On any failure, stop and preserve the report and JSON audit; do not convert a failed claim set, suppress errors, or manually edit report prose. Fix Skill/evidence/code before another user-approved Solar generation. A final pass requires all static/content and numeric checks plus an actual rendered PDF of 20 pages or fewer.

For the final report, use model `upstage/solar-pro4` with explicit `--variant max`. This is the project-required authoring model and matches the professor's grading environment. In the four one-call smoke tests, Mini 4.5 high scored 10/10, Pro 4 high 9/10, Pro 4 max 9/10, and Mini 4.5 max 10/10. Each setting was tested once on a small JSON evidence check; these scores do not predict full-report quality. Pro 4 high and max both omitted the simulated offline-demo versus live-inference distinction, so the current Skill makes that distinction mandatory. Mini max scored 10/10 but does not replace the required Solar Pro 4 report author. Pin the exact model and variant in every OpenCode command; the model catalog advertises a 131072 output ceiling but the CLI has no per-run output cap. The actual per-request context cap and provider transport retries are not exposed. Do not run iterative edit/QA cycles or a judge model.

# Local PDF rendering fallback

On this Windows machine, Word COM opened the test DOCX and counted its page, but `ExportAsFixedFormat` and `SaveAs2` did not finish within 30–40 seconds. The cause is not confirmed; do not label it a Word defect based on this test. LibreOffice is a free alternative with a documented headless `soffice --convert-to pdf:writer_pdf_Export` interface, but its Windows installer requires administrator rights and has not been installed. An available no-install fallback is the installed Microsoft Edge headless renderer. It was tested on a synthetic Markdown fixture containing a structure image, table and chemical symbols; its PDF was one page and passed `validate_report_package.py` against the corresponding fixture DOCX. This is not a final-report render and does not establish Word/PDF pagination equivalence.

After confirming a Solar-authored Markdown file exists and is nonempty, run this single ordered finalization command from the project root. It refuses to run if the Markdown is missing/empty and does not edit report prose:

```powershell
.venv\report-docx\Scripts\python.exe `
  skill/synthesis-report/scripts/finalize_report.py `
  --report report/metoprolol_final.md `
  --dir results/metoprolol `
  --evidence-manifest skill/synthesis-report/inputs/solar_report_evidence_manifest.json `
  --docx report/metoprolol_final.docx `
  --pdf report/metoprolol_final.pdf `
  --max-pages 20 `
  --edge-timeout 120 `
  --settle-timeout 15 `
  --overwrite-derived
```

The helper writes temporary HTML and an isolated Edge profile under ignored `.cache/edge-pdf-render/`. It embeds local report images and has a 120-second renderer timeout. Treat the PDF as the submission rendering and inspect its figures, tables and page count; DOCX and HTML-rendered PDF can paginate differently. LibreOffice headless syntax is documented at [LibreOffice file conversion filters](https://help.libreoffice.org/latest/en-US/text/shared/guide/convertfilters.html), and Windows installation prerequisites at [LibreOffice system requirements](https://business.libreoffice.org/system-requirements/).

## Controlled reasoning-test observations (2026-12-16)

All four approved one-call JSON evidence checks used identical frozen inputs. Scores were Mini 4.5 high 10/10, Pro 4 high 9/10, Pro 4 max 9/10, and Mini 4.5 max 10/10. Each configuration has n=1, so results are limited to this small task and do not establish general quality. The two Pro responses omitted that the official SynthEx offline demo is simulated and not live target inference; Mini max included this distinction. Across all calls: 133125 input, 3822 output, 22309 reasoning, 159256 total tokens; provider-reported cost $0.0425183. Recommend Pro 4 max for the final report because the project requires Pro 4 authorship and the professor will use max reasoning. Mini max tied for the highest observed score with Mini high, but is not the required report author. The current Skill strengthens the missed SynthEx requirement. Details: `report/solar_reasoning_comparison_2026-12-16.md` and per-run logs. This historical comparison does not describe current report status; read `PROGRESS.md` and inspect current artifact files before drafting.

PDF renderer stress tests passed for a synthetic five-page fixture with four tables, embedded structure images, page breaks and preserved chemical-symbol code points; the 20-page validator rejected a 21-page fixture for the expected reason. These are renderer/validator fixtures only, not a submitted report or proof of DOCX/PDF pagination equivalence. Reproducible fixture Markdown is in `logs/pdf_fixtures/`; summary is `logs/pdf_fixture_validation_2026-12-16.json`.


## Mandatory SynthEx status wording and PDF fixture replay

For every target analysis and reasoning-comparison response, explicitly report both facts: (1) whether live SynthEx inference for this target was run, and (2) the official offline demo is simulated and does not count as live target inference. A generic `not_run` status alone is incomplete. Cite the model manifest or run record. This check is mandatory because both Pro 4 high and Pro 4 max omitted the offline-demo distinction under the same frozen task; Mini 4.5 high included it.

The Edge headless PDF path and page-limit validator were tested using tracked fixtures. Re-run the multipage pass and 21-page rejection from the repository root (the second validator is expected to exit 1):

```powershell
.venv\report-docx\Scripts\python.exe skill/synthesis-report/scripts/md_to_docx.py logs/pdf_fixtures/multipage_test.md .cache/docx-pdf-preflight/multipage_test.docx
.venv\report-docx\Scripts\python.exe skill/synthesis-report/scripts/md_to_edge_pdf.py logs/pdf_fixtures/multipage_test.md .cache/docx-pdf-preflight/multipage_test.pdf --timeout 120 --settle-timeout 15
.venv\report-docx\Scripts\python.exe skill/synthesis-report/scripts/validate_report_package.py --docx .cache/docx-pdf-preflight/multipage_test.docx --pdf .cache/docx-pdf-preflight/multipage_test.pdf --max-pages 20 --require-visuals
.venv\report-docx\Scripts\python.exe skill/synthesis-report/scripts/md_to_docx.py logs/pdf_fixtures/page_limit_21.md .cache/docx-pdf-preflight/page_limit_21.docx
.venv\report-docx\Scripts\python.exe skill/synthesis-report/scripts/md_to_edge_pdf.py logs/pdf_fixtures/page_limit_21.md .cache/docx-pdf-preflight/page_limit_21.pdf --timeout 120 --settle-timeout 15
.venv\report-docx\Scripts\python.exe skill/synthesis-report/scripts/validate_report_package.py --docx .cache/docx-pdf-preflight/page_limit_21.docx --pdf .cache/docx-pdf-preflight/page_limit_21.pdf --max-pages 20 --require-visuals
```

Expected fixture results: multipage PDF 5 pages and validator pass; page-limit PDF 21 pages and validator rejection `PDF exceeds page limit: 21>20`. These fixtures test the renderer/validator, not final-report pagination. For the actual submission, render the final Markdown with Edge and validate the paired DOCX/PDF; do not claim the 20-page requirement passes until that actual PDF is checked.

## Final-report reasoning recommendation from the four-cell check

For the final report, use model ID `upstage/solar-pro4` with explicit `--variant max`. The project requires Solar Pro 4 authorship, and the professor plans to assess the report in a max-reasoning environment. This is an assignment-alignment decision, not evidence that Pro 4 max scored best: the one small JSON task scored Mini 4.5 high 10/10, Pro 4 high 9/10, Pro 4 max 9/10, Mini 4.5 max 10/10. Each cell ran once, so the comparison does not establish full-report accuracy or repeatability. Mini max had the highest observed score, but it is not the required final-report author. Do not describe max as empirically superior to high.

The user will run the minimum prompt after selecting Solar Pro 4 and max reasoning in OpenCode. For a CLI launch, the exact same short prompt can be passed directly; the project Skill source is already registered. No API request is made by merely preparing this command:

```powershell
$task = 'skill/ 폴더의 지침에 따라 최종 보고서를 작성해 줘.'
opencode.cmd run $task --dir . --model upstage/solar-pro4 --variant max
```

The report-generation pass must cite the evidence manifest and state execution status for each model. EPI Suite values are estimates, not measurements. Patent experimental yields and purities are not model predictions. The current Skill requires an explicit sentence distinguishing the official simulated SynthEx offline demo from live target inference because both Pro 4 test responses omitted it. Treat any statement here about report-generation status as historical; check current outputs before drafting. A later audit found that the generated report mislabeled the structure `O=C(OO)c1cccc(Cl)c1`, omitted direct official repository hyperlinks, and included stale workflow-status statements. These are material Skill/evidence QA findings: verify reagent identity from structures and source records, provide clickable repository and primary-data URLs, and dynamically reconcile generated artifacts and execution status before final prose.

## Harness availability and credential boundary (2026-12-16)

- The supported final authoring path is OpenCode with project Skill directory `./skill`, model `upstage/solar-pro4`, and explicit `--variant max`. The project has an Upstage auth entry in OpenCode's private auth store; never print, copy, or commit that credential.
- Pi can use the same canonical Skill through `.agents/skills/synthesis-report/SKILL.md`. A credential-free OpenAI-compatible provider template is `skill/synthesis-report/harnesses/pi-upstage.models.template.json`. Pi's `xhigh` is mapped to provider reasoning effort `max`; this requires a separately approved API smoke request to verify on the wire before claiming Pi parity. Do not copy OpenCode auth into Pi.
- Feynman supports custom OpenAI-compatible providers generally, but its current policy rejects Pro-class model IDs. Do not bypass this restriction with aliases. Feynman can be marked Skill-discovery-ready only; Solar Pro 4 execution is blocked.
- For all harnesses, Skill discovery is distinct from actual model execution. Record a real request and usage telemetry before marking an inference test successful. Use one call, no retry/judge loop, and stop if auth/quota/usage is abnormal.
- For structural interpretation, Discovery Studio Ball-and-stick/CPK images are visualization only. RDKit/FreeSASA results are a separate static single-conformer surface-exposure proxy; neither is a validated reaction-accessibility, kinetic, selectivity, or yield prediction.
