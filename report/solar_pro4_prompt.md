# Solar Pro 4 최종 보고서 생성 프롬프트 (실행 전 승인 필요)

> 아래는 준비된 프롬프트다. Solar Pro 4를 호출하거나 최종 보고서를 쓰라는 승인으로 해석하지 않는다. Solar Pro 4 사용 및 보고서 생성 전 사용자 확인을 받는다.

```text
프로젝트의 canonical Skill인 `skill/synthesis-report/SKILL.md`를 먼저 읽고 모든 규칙을 따른다. 분석 대상은 사용자 확정 Metoprolol free base이며 입력 SMILES는 `COCCc1ccc(OCC(O)CNC(C)C)cc1`이다.

아래 파일이 현재 세션에서 실제로 열리는지 먼저 확인한다. 파일 접근이 안 되는 경우에는 빈칸을 추정하지 말고 읽지 못한 경로 목록과 함께 중지한다.
- AGENTS.md, README.md
- reference/ai_synthesis_final_project_example/README.md 와 해당 `skill/synthesis-report/SKILL.md` (제출 형식/요구 확인 용도만)
- results/metoprolol/input.json, model_versions.json, normalized/evidence_index.json, failures.md
- results/candidate_screening/metoprolol/* 및 `results/model_smoke_tests/askcos/`, `results/candidate_screening/parrot_candidate_conditions_2026-12-15.csv`
- results/epi_suite_metoprolol/ 및 results/epi_suite_route_materials/analysis.md, comparison.csv, validation.json
- results/mopac_metoprolol/summary.json, results/metoprolol/figures/, results/candidate_screening/figures/
- results/yieldbert_reference_dataset/heldout_metrics.json, results/drfp_reference_dataset/heldout_metrics.json
- report/metoprolol_model_patent_comparison_2026-12-16.md, report/additional_analyses_and_harness_review_2026-12-16.md, report/score_coverage_audit_2026-12-16.md, report/final_skill_readiness_audit_2026-12-16.md

참조 폴더의 Propranolol 모델 출력과 보고서는 교수님 예시이지 Metoprolol 실험/실행 결과가 아니다. 이를 대상 물질의 수치·모델 결과로 인용하지 않는다. Aspirin/Paracetamol 폴더는 일반화 smoke이며 Metoprolol 결과가 아니다.

`report/metoprolol_final.md`에 한국어 제출 보고서 원고를 작성한다. 본문을 직접 편집하지 않는 원칙에 따라 이 파일은 Solar Pro 4가 생성한다. 대략 20쪽 이하 DOCX에 맞게 간결하게 구성하고 최소 다음 절을 넣는다: 요약 및 대상/선정 근거; 구조·SMILES; 단계별 합성 경로 그림과 원료/중간체; AiZynthFinder·ASKCOS·Parrot 결과 및 모델별 조건 비교; 특허 실험 조건·수율; Yield-BERT/DRFP의 학습범위와 적용 불가 판정; 6개 모델의 URL/commit/환경/가중치/실행 상태; EPI Suite 실측값 대조·상태/온도/용매/정제 관계; MOPAC; Discovery Studio와 하네스의 미실행/제약; 실패·한계·외부 의존성; 재현 명령; evidence-grounded 결론.

엄격한 증거 구분:
- 실제 실행, 실패, 미실행, benchmark, 모의 offline demo를 각각 표시한다.
- planner/condition rank를 수율·확률로 부르지 않는다.
- 특허의 80% 이론 수율/98% GC purity와 약 95% 이론 수율/96% purity는 문헌의 실험 보고값으로 출처와 함께 쓴다. 모델 예측으로 취급하지 않는다.
- Metoprolol route target Yield-BERT/DRFP 값은 미실행/적용 불가다. held-out benchmark는 별도 데이터셋 평가라고 표시한다.
- EPI Suite 결과는 모두 ESTIMATED다. 작은 물질에 큰 편차가 있고 service 상태가 degraded였음을 숨기지 않는다. 같은 압력/고체형의 실측값이 없으면 미확인으로 표시한다.
- Discovery Studio 설치·접근성 계산과 OpenCode/Pi/Feynman의 authenticated LLM Skill 실행은 미실행이다. MOPAC 3D 그림은 Discovery Studio 결과나 접근성 점수가 아니다.
- GitHub만으로 재현할 수 없는 외부 weights/data, WSL/Docker, MOPAC, provider account/API 및 PDF renderer를 명시한다.
- 구조/그림은 제공된 프로젝트 그림만 사용하고 실제 Metoprolol 데이터/근거를 캡션에 적는다. 파일이 열리지 않으면 임의 그림을 만들지 않는다.
- 본문 수치마다 추적 가능한 결과 파일 또는 특허/NIST/EPA/TCI 등 직접 출처를 가리킨다. 근거가 없으면 미확인이라고 쓴다.
- 결론에서 실제 근거가 허용하는 범위만 말한다. 합성 절차 제안은 모델 후보와 문헌 사실을 분리하고 실험 검증이 되었다고 주장하지 않는다.

완성한 Markdown 원고만 출력 경로에 저장한다. DOCX/PDF 생성이나 원격 업로드를 하지 않는다. 생성 후 `check_numbers.py` 및 Markdown→DOCX/PDF 검증을 별도 단계로 실행할 수 있도록 각 그림 경로는 repository-relative로 유지한다.
```

## Solar 생성 이후 실행 명령

Solar Pro 4 인터페이스에서 위 파일 접근을 허용하고 프롬프트를 실행한 다음 아래를 프로젝트 루트에서 사용한다.

```powershell
# 숫자 출처 간이 점검(결과 트리의 raw/metadata에 포함된 수치와 일치하는지 검사)
.venv/report-docx/Scripts/python.exe skill/synthesis-report/scripts/check_numbers.py --report report/metoprolol_final.md --dir results

# DOCX 생성
.venv/report-docx/Scripts/python.exe skill/synthesis-report/scripts/md_to_docx.py report/metoprolol_final.md report/metoprolol_final.docx

# PDF 렌더러가 별도로 설치·사용 가능해진 다음에만 실행; DOCX와 실제 렌더 PDF 둘 다 요구
.venv/report-docx/Scripts/python.exe skill/synthesis-report/scripts/validate_report_package.py --docx report/metoprolol_final.docx --pdf report/metoprolol_final.pdf --max-pages 20 --require-visuals
```

현재 프로젝트에서 PDF renderer를 확인하지 못했다. PDF가 없거나 암호화됐거나 20쪽을 넘으면 검증기는 실패해야 하며, 제출 통과로 표시하면 안 된다. Solar Pro 4가 만든 prose를 사람이 손으로 수정하지 않는다. 수치/근거/가독성 오류는 evidence나 Skill을 고쳐 Solar Pro 4에서 재생성한다.
