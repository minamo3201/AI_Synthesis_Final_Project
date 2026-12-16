# 최종 제출 준비 및 가산점 항목 감사

감사 기준일: 2026-12-16. 분석 물질은 사용자가 확정한 Metoprolol free base다. Solar API 호출, 최종 보고서 생성, 프로그램 설치, 사용자 등록은 이 감사에서 하지 않았다.

## 교수님 요구사항 및 채점 기준 대조

| 항목 | 교수님 요구/배점 | 현재 근거와 판정 | 남은 작업 |
|---|---|---|---|
| 프로젝트 및 제출물 | GitHub 저장소, 20쪽 이하 DOCX 또는 PDF | 원격 저장소와 실행 근거가 있다. 교수님 원본 ZIP은 저장소에서 찾지 못했고 추출본만 보존한다. 최종 보고서 파일은 아직 없다. | 보고서 생성 후 DOCX/PDF 변환 및 실제 PDF 20쪽 이하 검사 |
| 합성 정보 다양성 (30) | 경로, 조건, 수율 정보의 비교 | AiZynthFinder 실제 경로, ASKCOS/Parrot 실제 조건 결과, 특허의 단계별 실험 조건·수율이 별도 근거로 있다. SynthEx live target 추론은 미실행, 오프라인 데모는 모의 실행이다. Yield-BERT/DRFP는 현재 반응에 유효한 수율을 제공하지 않았다. | 각 결과의 출처와 적용 범위 명시. 실험 수율과 모델 진단값을 혼합하지 않기 |
| 가독성·화학 구조 이미지 (30) | 읽기 쉬운 보고서와 구조 이미지 | 구조 PNG, 경로/조건 그림, MOPAC 3D·descriptor 그림이 준비되어 있다. 최종 문서 배치와 PDF 렌더링은 미검증이다. | Solar 생성 문서의 그림 크기·표 줄바꿈·페이지 나눔을 확인 |
| Skill 재현성 (20) | 물질 입력 Skill 및 Skill로 보고서 재생성 | canonical Skill, runner, 잠금 파일, 결과 manifest와 입력 검증기가 있다. 입력 manifest preflight 44개 파일 통과, Skill 감사 13/13 통과. Aspirin AiZynth 실제 smoke 및 별도 input-only 검사가 있으나 전체 6모델 clean-clone 재현은 아니다. | Solar Pro 4가 Skill과 evidence 파일에 실제 접근하는지 사용자 인터페이스에서 확인하고, 생성 뒤 후처리 검증 |
| 추가 분석 (20) | OpenCode/Pi/Feynman, MOPAC, EPI Suite, Discovery Studio | MOPAC PM7 5개 고립 분자 계산, EPI Suite Web beta 추정 8개 물질, 하네스 설치/Skill 발견 진단이 있다. DS는 미설치·미실행. OpenCode/Pi/Feynman에서 동일 Skill을 이용한 LLM 모델 호출은 인증이 없어 미실행. | Discovery Studio를 사용자가 등록·설치한 뒤 3D 시각화. 추가 하네스 모델 호출은 사용자 계정/비용 승인 후에만 가능 |

이는 점수 예측이 아니라 현재 증거 상태 감사다. 추가 분석 배점 20점 중 일부 근거는 확보했지만 Discovery Studio 분석과 하네스 간 모델 호출 비교는 완료되지 않았다.

## Discovery Studio Visualizer 준비 상태

- 공식 다운로드 페이지는 무료 BIOVIA Discovery Studio Visualizer 다운로드를 안내하며 양식을 통한 등록을 요구한다. 에이전트는 등록이나 개인정보 입력을 하지 않았다. Visualizer는 구조 시각화와 기본 분석을 위한 무료 제품으로 안내되며, 고급 시뮬레이션은 별도 라이선스 제품 범위다.
- 준비된 입력은 `results/metoprolol/figures/metoprolol_mopac_pm7_geometry.sdf`다. 크기 4,122 bytes, SHA-256 `1b30ef1a8f8ea3a7a5b3d2d86f85b7258cd676a3dbd0135e9b2b31834a909376`, V2000 SDF의 원자/결합 수 44/44, 전하 0이다. 입력은 기존 MOPAC PM7 기체상 최적화 구조이며 실험 결정 구조가 아니다. 같은 좌표의 PNG도 `results/metoprolol/figures/metoprolol_mopac_pm7_3d.png`에 있다.
- SDF는 BIOVIA 생태계의 MDL 구조 포맷으로 공식 자료에서 지원 포맷에 포함된다. Visualizer에서 실제 파일 열기/파싱은 아직 확인되지 않았으므로 설치 뒤 원자 수·결합·수소·중성 free-base 상태와 좌표를 대조해야 한다.

사용자 직접 절차:

1. [공식 Visualizer 다운로드 페이지](https://discover.3ds.com/discovery-studio-visualizer-download)에 접속해 본인 정보로 등록 양식을 제출하고 Windows 설치 파일을 직접 받는다. 계정 비밀번호나 개인정보를 프로젝트에 저장하거나 공유하지 않는다.
2. 설치 프로그램의 게시자와 출처를 확인한 뒤 설치한다. 관리자 권한 요청이 표시되면 승인 없이 진행하지 말고 중단한다.
3. Visualizer에서 `results/metoprolol/figures/metoprolol_mopac_pm7_geometry.sdf`를 연다. 입력 SHA-256, 프로그램 버전, 파싱된 원자/결합 수, 화면 표현과 조작을 기록한다.
4. 3D ball-and-stick 또는 유사 표현으로 보기 좋게 배치하고 이미지로 내보낸다. 해당 파일을 `results/metoprolol/figures/`에 저장하고 캡션/로그에 “MOPAC PM7 기체상 최적화 구조의 시각화”라고 표시한다.
5. Visualizer에서 실제 수행한 기능만 기술한다. 반응물 접근성 점수, 도킹, 결합 에너지, 결정 구조를 계산·검증한 것으로 주장하지 않는다. 설치 화면에서 해당 분석 기능이 확인되지 않으면 3D 시각화만 추가 분석으로 기록한다.

공식 출처: [무료 다운로드 및 등록 안내](https://discover.3ds.com/discovery-studio-visualizer-download), [Visualizer 기능 소개](https://www.3ds.com/products/biovia/discovery-studio/visualization), [BIOVIA 포맷 자료(SDF 포함)](https://www.3ds.com/products/biovia/pipeline-pilot/chemistry-collections), [Visualizer가 무료 기본 시각화 도구이고 고급 계산은 별도 제품임을 설명하는 공식 안내](https://discover.3ds.com/biovia-discovery-studio-simulation).

## EPI Suite 물성 및 공정 연계

기존 batch에는 경로 주요 출발물질/시약/중간체, 특허 용매와 모델 대안 용매를 포함한 7개 물질이 있고, Metoprolol 본체 추정까지 합해 8개 identity가 저장되어 있다. `comparison.csv` 및 개별 JSON에서 추정값임을 확인했다. 모든 batch 응답 `experimentalValues`는 빈 배열이며 `selectedValue.valueType=ESTIMATED`다. 따라서 EPI 값은 측정값이 아니다.

이미 확보한 비교는 다음과 같다: 4-(2-methoxyethyl)phenol은 EPI MP 47.05 °C와 공급자 표기 MP 범위 약 41–45 °C가 대략 가깝지만 BP 값은 감압 자료와 상압 예측이라 직접 대조할 수 없다. Epichlorohydrin은 EPI MP −58.39 °C가 보고된 값에 가깝고 BP 123.37 °C는 NIST/캐나다 정부 자료의 약 115–117 °C보다 높다. Isopropylamine·isopropanol·methanol은 EPI BP/MP 편차가 있어 공정 설계 근거로 부적합한 예가 포함된다. 물은 예측이 물리적으로 명백히 비현실적이다. Glycidyl ether 중간체는 같은 화학형의 측정값을 확인하지 못했다. Metoprolol free base도 동일형의 신뢰할 만한 BP/MP 대조값이 확인되지 않았다. 자세한 수치는 `results/epi_suite_route_materials/analysis.md`에 있다.

특허 조건과의 제한적 연계: 1단계 50–60 °C에서 phenol 출발물질은 공급자 MP 범위보다 높아 액상일 가능성을 시사하고 epichlorohydrin의 문헌 정상 비점은 해당 반응 온도보다 높다. 2단계에서 isopropanol의 정상 비점은 약 82 °C, isopropylamine은 약 33 °C여서 휘발성 차이가 공정에서 고려될 수 있다. 이는 순수 성분의 물성 참고일 뿐 혼합물의 실제 상·환류 온도나 안전 설계, 용매 적합성을 증명하지 않는다. 증류 조건은 특허에 기록된 실험 절차로만 인용한다. 추정 BP/MP만으로 조건을 권고하지 않는다.

## 하네스 재현성

| 하네스 | Skill 발견/환경 점검 | 실제 모델 실행 |
|---|---|---|
| OpenCode 1.19.6 | 프로젝트 설정에서 canonical `./skill` 경로 및 Skill 발견을 확인 | Solar 비교 실험 외의 하네스 재현 호출은 미실행. provider 인증이 요구됨 |
| Pi 0.73.1 | offline RPC가 `skill:synthesis-report`를 열거해 등록/발견 확인 | provider 인증이 없어 미실행 |
| Feynman 0.5.85 | `doctor`에서 런타임·지원 모델 진단. Skill 특정 로딩은 독립 검증하지 않음 | 인증 provider가 없어 미실행 |

세 하네스의 스킬 발견 여부는 실제 보고서 실행 성공과 다르다. 계정 로그인이나 API key 입력은 사용자 승인 없이 하지 않는다. 기존 명령과 차이는 `report/additional_analyses_and_harness_review_2026-12-16.md`에 있다.

## 짧은 프롬프트·근거 접근 점검

현재 OpenCode 프로젝트 설정은 `opencode.jsonc`의 `skills: ["./skill"]`이며 canonical Skill은 `skill/synthesis-report/SKILL.md`다. `@synthesis-report`를 지정하는 프로젝트 명령 템플릿이 Skill 내부에 있다. 다만 사용자가 제시한 평문 한 줄 프롬프트만으로 외부 Solar 웹 인터페이스가 로컬 폴더를 자동 열어 읽는 것은 이 환경에서 검증할 수 없다. 실제 보고서 생성은 OpenCode에서 프로젝트 Skill을 명시적으로 활성화하거나 Solar 세션에 저장소의 파일을 제공해야 한다. 모델 호출 없이 입력 preflight만 수행했다.

`python skill/synthesis-report/scripts/validate_report_inputs.py` 결과: 44개 필수/연결 파일 검사, 누락 0, 대상명/SMILES/모델 manifest 일치, 오류 0. expected outputs인 Markdown/DOCX/PDF는 모두 아직 없다. `audit_skill_requirements.py`는 13/13 통과. 이 결과는 파일 존재성·지침 항목 점검이지 내용 정확성 검증이나 Solar의 파일 접근 증명은 아니다.

## 보고서 구성, 사용량 및 오류 대응

- 최종 원고에 필요한 핵심 evidence manifest는 `skill/synthesis-report/inputs/solar_report_evidence_manifest.json`이다. 모델 상태·커밋·raw 근거 인덱스, 특허 비교, EPI 표, MOPAC 요약, 별도 dataset benchmark, 실패 기록, 추가 분석/채점 감사가 포함된다. 구조/경로 이미지는 `results/metoprolol/figures/`에서 참조한다.
- 네 번의 기존 소규모 Solar 테스트 누적값은 입력 133,125, 출력 3,822, reasoning 22,309, 총 159,256 tokens, provider 보고 비용 $0.0425183이다. 각 설정 n=1의 소규모 JSON 과제였으므로 이를 최종 보고서 예상 비용으로 외삽하지 않는다. Pro 4 max 한 건은 입력 33,276, 출력 871, reasoning 1,055, 총 35,202 tokens, 보고 비용 $0.012294였다. 이는 비교 당시 호출의 관측치다.
- OpenCode 카탈로그상 모델 한도는 context 524,288/output 131,072였지만 비교 당시 per-request context cap과 transport retry 세부정보는 노출되지 않았고 별도 output cap도 설정되지 않았다. 이 값을 실제 계정의 보장 한도처럼 해석하지 않는다. 최종 생성 때 파일 전체를 한 호출에 넣을지, 입력이 한도를 넘는지, 계정별 가격이 어떻게 적용되는지는 실행 전에 해당 인터페이스에서 확인한다. 현재 API 가격으로 최종 비용을 단정할 근거는 없다.
- 권장 호출은 Solar Pro 4 `upstage/solar-pro4`, reasoning `max`; 짧은 요청은 `report/solar_pro4_prompt.md`에 있다. Solar 호출/보고서 생성은 이번 작업에서 하지 않는다.
- 실패 시 자동 재시도 또는 반복 편집·QA 호출을 하지 않는다. 우선 exit code와 마지막 오류를 저장하고, 인증/quota 오류는 중단한다. 출력 일부만 생겼으면 최종 보고서로 취급하지 말고 원본 출력/사용량 이벤트를 보존한다. 근거 경로가 빠지면 `validate_report_inputs.py`로 누락 경로를 확인한다. 변환/페이지 초과는 DOCX를 직접 고치지 않고 Skill 또는 입력 근거를 개선한 뒤 필요한 경우 사용자의 새 Solar 승인을 받는다. PDF는 Edge renderer를 쓰고 `validate_report_package.py --max-pages 20 --require-visuals`로 실제 페이지 수를 검사한다.

## 판정

근거·Skill·변환 검증 기능은 **준비됨**. 최종 제출은 **아직 준비 완료가 아님**: 교수님 ZIP 원본은 저장소에 없고 추출본만 있으며, Discovery Studio와 하네스 실행은 미완료이고 Solar 웹 인터페이스의 로컬 evidence 접근은 미검증이다. 가장 빠른 남은 순서는 (1) 보고서 생성 인터페이스에서 Skill/evidence 접근 보장, (2) 사용자 확인 후 Solar Pro 4 max 1회 생성, (3) 숫자·인용·구조/표 검사, (4) DOCX 변환, Edge PDF 출력, 실제 20쪽 검사다. Discovery Studio 시각화는 사용자가 등록·설치한 경우 별도로 수행할 가산점 보완이다.
