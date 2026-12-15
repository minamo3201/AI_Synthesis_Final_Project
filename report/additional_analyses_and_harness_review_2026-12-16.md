# 추가 분석 및 Skill 하네스 호환성 점검

작성일: 2026-12-16 (Asia/Seoul). 이 문서는 실행 가능성과 실제 실행 여부를 구분한다.

## SynthEx: 무료 실제 추론 여부

- 저장소의 기본 provider/model은 Gemini `gemini-3.1-pro-preview`이며 실행 경로는 API credential이 필요하다. 본 프로젝트에서는 키가 없고 유료 요청을 승인받지 않았으므로 실제 API 추론을 호출하지 않았다.
- Google 공식 가격표는 이 모델의 표준 API 무료 구간을 `Not available`로, 유료 입력/출력을 각각 100만 토큰당 USD 2/12 (최대 200k-token prompt 구간)로 표기한다. 따라서 현재 고정된 기본 모델로는 무료 API 추론이 불가능하다. 다른 모델로 override할 수 있는지와 결과 동등성은 검증하지 않았으며 무료라고 가정하지 않는다.
- 공식 Linux offline demo는 앞서 실행 완료했지만 simulated demonstration이다. 이 결과는 Metoprolol 예측이 아니며 이번 검토에서도 재실행하지 않았다.
- 근거: `models/SynthEx/src/synthex/config.py`, `models/SynthEx/README.md`, [Google Gemini API pricing](https://ai.google.dev/gemini-api/docs/pricing).

## MOPAC 계산 검증과 그림

- 새 PM7 계산은 반복하지 않았다. 기존 다섯 분자의 MOPAC `.out` SHA-256, `JOB ENDED NORMALLY` marker 및 gradient norm ≤0.1을 파이프라인에서 확인했다. 두 ASKCOS raw response SHA-256도 대응 status JSON과 대조했다. 검증 세부사항: `results/candidate_screening/metoprolol_evidence_validation.json`.
- HOMO/LUMO와 dipole 그림은 기존 계산값에서 생성했다: `results/candidate_screening/figures/mopac_pm7_descriptors.png`.
- 이는 기체상 isolated-molecule descriptor 요약이며 반응 장벽, 용액상 반응성, BP/MP 또는 수율 측정이 아니다. 서로 다른 조성의 heat of formation을 반응에너지로 비교하지 않는다.

## EPI Suite 및 Discovery Studio

- EPI Suite는 Windows 기반의 screening-level 추정 프로그램이며 MPBPWIN이 물성 추정 모듈에 포함된다. EPA는 현재 다운로드형 v4.11 실행의 기술 문제를 공지하고 웹 beta v1.0 사용을 안내한다. 본 컴퓨터에서는 설치, 로그인, 실행을 하지 않았다. 따라서 Metoprolol의 계산 BP/MP 결과는 없다. [EPA EPI Suite 안내](https://www.epa.gov/tsca-screening-tools/epi-suitetm-estimation-program-interface).
- BIOVIA Discovery Studio Visualizer는 interactive 3D viewing용 무료 제품으로, 다운로드 폼 제출이 필요하다. 계정·개인정보를 제출하지 않았고 설치/실행하지 않았다. 무료 Viewer만으로 반응물 접근성 분석을 제공하는지는 공식 자료에서 확인하지 못했다. Discovery Studio Simulation은 별도 SaaS 제품이므로 이 분석은 수행하지 않았다. [Visualizer 다운로드](https://discover.3ds.com/discovery-studio-visualizer-download), [Discovery Studio Simulation](https://discover.3ds.com/biovia-discovery-studio-simulation).

## OpenCode, Pi, Feynman

- OpenCode 1.19.6이 Windows에 설치되어 있다. 프로젝트 `opencode.jsonc`에서 canonical Skill 폴더를 source로 등록했고, `opencode debug skill`에 `synthesis-report`와 정확한 canonical `SKILL.md` 경로가 표시되는 것을 확인했다. 모델 호출/로그인/API 요청 없이 발견(discovery)만 검증했다.
- Pi 및 Feynman 실행파일은 Windows/WSL PATH에서 발견되지 않았다. 실제 상호작용 테스트는 미실행이다. Pi는 `.agents/skills/` 및 폴더형 `SKILL.md`를 공식 지원한다. Feynman은 Pi 기반 harness이며 공식 설치 안내가 `.agents/skills` repo scope를 제공한다. canonical 파일 중복을 피하도록 `.agents/skills/synthesis-report/SKILL.md`에 forwarding entry를 두고 실제 프로젝트 Skill 경로를 가리켰다. 이는 구조 호환성 검토이며 runtime 동작 검증은 아니다. [Pi Skills](https://docs.pi.dev/latest/skills), [Feynman 설치](https://feynman.is/docs/getting-started/installation/), [Feynman package stack](https://feynman.is/docs/reference/package-stack/).

## 추가 점검 결론

MOPAC과 OpenCode discovery는 검증되었다. EPI Suite와 BIOVIA는 접근/설치 조건 때문에 미실행이며, Pi/Feynman의 실제 harness run도 미실행이다. 어느 미실행 항목에서도 예측 결과나 성공을 가정하지 않았다.
