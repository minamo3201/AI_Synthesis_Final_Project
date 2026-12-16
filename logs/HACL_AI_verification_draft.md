# AI 검증로그 서술형 초안

> 교수님 제공 양식의 기본정보, 숙련도 체크박스, 최종 확인 및 서명란은 원본 HWPX와 대조한 뒤 직접 작성해야 합니다. 이 초안은 프로젝트 기록을 바탕으로 작성하였습니다. Solar Pro 4 max 보고서는 생성되어 형식 검증을 통과하였으나, 내용 감사에서 중대한 수정 필요 사항이 확인되어 제출 가능한 최종본으로 판정하지 않았습니다.

## ① 사용 AI 도구

프로젝트 계획, 코드, 분석 및 기록 정리에는 Codex 코딩 에이전트를 사용하였습니다. 별도로 확인한 Codex CLI 버전은 0.177.4였습니다. 현재 코딩 에이전트의 정확한 백엔드 model ID와 배포 버전은 확인할 수 없어 임의로 기재하지 않았습니다.

OpenCode 1.19.6에서 Upstage Solar Pro 4와 Solar Mini 4.5를 사용하여 reasoning 비교 실험을 수행하였습니다. Solar Mini 4.5 high/max와 Solar Pro 4 high/max 설정을 각각 한 번씩 소규모 JSON 과제에 적용하였습니다. 최종 보고서 작성에 필요한 모델은 Solar Pro 4이며, 교수님의 채점 환경을 고려해 max를 권장 설정으로 기록하였습니다.

Pi 0.73.1과 Feynman 0.5.85를 설치하고 Skill 검색 및 로컬 진단을 확인하였습니다. Pi에서는 인증정보 없이 설정 파일이 모델 목록에 나타나는지만 확인했고, Feynman은 인증된 모델이 없어 실행하지 않았습니다. Feynman은 Solar Pro 4와 같은 Pro급 모델 ID를 차단하였습니다. 따라서 두 하네스에서 Solar Pro 4 실제 추론을 완료했다고 기록하지 않았습니다. ChatGPT의 별도 모델 호출과 정확한 버전은 프로젝트 기록에서 확인하지 못해 미확인으로 남겨 두었습니다.

## ② 입력 프롬프트 요약

사용자는 공식 모델 저장소 여섯 개의 다운로드와 버전 확인, 독립 실행 환경 구성, CPU 실행 및 결과 검증을 요청하였습니다. 이후 Metoprolol을 최종 분석 대상으로 확정하고, 합성 경로·조건·특허 수율·물성·양자화학·3D 시각화 자료를 비교하며 Skill과 재현 절차를 보완하도록 요청하였습니다.

Solar reasoning 비교에는 동일한 Skill 스냅샷과 11개 입력 자료를 사용한 소규모 JSON 검증 프롬프트를 사용하였습니다. 이 과제는 최종 보고서가 아니었습니다.

사용자는 최종 보고서 생성에 “skill/ 폴더의 지침에 따라 최종 보고서를 작성해 줘.”라는 최소 프롬프트를 실제 입력하였습니다. OpenCode 기록의 개인정보 보호용 export에서는 프롬프트 본문을 독립적으로 읽을 수 없었으나, 사용자가 실행 문구와 성공 결과를 확인하였습니다.

## ③ AI 출력 결과 요약

AiZynthFinder, ASKCOS, Parrot의 실제 Metoprolol 실행 결과를 수집하였습니다. AiZynthFinder는 CPU에서 경로 검색을 수행했고 ASKCOS와 Parrot은 WSL2 CPU 환경에서 반응 조건 순위를 출력하였습니다. 경로·조건 순위 점수는 수율이나 실험 성공확률로 해석하지 않았습니다.

SynthEx의 공식 offline demo와 다섯 개 checkpoint 검증은 완료하였지만, 이는 시뮬레이션입니다. Metoprolol의 실시간 SynthEx 추론은 수행하지 않았습니다. Yield-BERT와 DRFP는 각각 공개 benchmark에서 별도로 검증하였고, 두 결과를 Metoprolol 특허 단계의 수율 예측으로 사용하지 않았습니다. Yield-BERT benchmark의 MAE는 약 4.21 percentage points, R²는 약 0.948이었고 DRFP 기반 별도 회귀 benchmark의 MAE는 약 20.80 percentage points, R²는 약 0.232였습니다.

특허 US6252113B1에 보고된 단계별 수율과 순도는 실험 보고값으로 정리하였습니다. Metoprolol 단계의 실험 수율로 AI 모델 예측값을 만들어내지 않았습니다. EPI Suite는 Metoprolol 및 주요 route material의 끓는점·녹는점 추정 결과를 제공하였고, 응답값을 실측값과 분리하였습니다. MOPAC PM7 계산은 WSL2 CPU에서 다섯 분자에 대해 완료하였습니다. Discovery Studio에서는 제가 MOPAC SDF를 열어 Ball-and-stick 및 CPK 이미지를 저장하였습니다. RDKit/FreeSASA는 단일 conformer의 별도 표면 노출 proxy로 계산하였으며 Discovery Studio의 반응 접근성 계산으로 표현하지 않았습니다.

Solar reasoning 비교 점수는 Mini 4.5 high 10/10, Pro 4 high 9/10, Pro 4 max 9/10, Mini 4.5 max 10/10이었습니다. 각 설정은 한 번만 검사했으므로 일반적인 모델 우열로 해석하지 않았습니다.

선행 OpenCode 시도에서는 manifest 검증 뒤 `check_numbers.py` 필수 인수가 누락되어 실패하였습니다. 이후 사용자가 최소 프롬프트로 Solar Pro 4 max 보고서를 생성하였고 Markdown, DOCX, PDF 세 파일이 만들어졌습니다. PDF는 12쪽이며 패키지 검증기가 4개 이미지, 21개 표, 178개 문단과 함께 통과하였습니다. 다만 내용 감사에서 mCPBA 구조의 이름 오류, OpenCode 실행 상태 오류, 최종 PDF가 렌더되지 않았다는 오래된 문장 및 모델 공식 저장소 링크 누락을 발견하였습니다. 따라서 형식 검증 성공과 내용상 제출 준비 완료를 구분하였습니다.

## ④ 검증 과정 및 오류·환각 검증

프로그램 실행 오류와 모델 한계를 나누어 기록하였습니다. Windows PowerShell 실행 정책이 OpenCode `.ps1` 실행을 막았을 때 정책을 바꾸지 않고 `.cmd` 실행 파일을 사용하였습니다. 모델별 의존성이 다른 문제는 독립 환경과 WSL2 Ubuntu를 사용하여 해결하였습니다. ASKCOS Docker build 과정에서 BuildKit `buildx`가 없어 빌드가 실패했지만, 프로젝트 runner에 legacy builder fallback을 적용한 뒤 서비스를 실행하였습니다.

SynthEx Windows offline demo에서는 checkpoint digest 검증이 실패하였습니다. WSL2 Linux에서 기존 자료와 같은 공식 커밋으로 offline demo를 검증해 다섯 checkpoint의 검증을 통과하였습니다. Windows 실패의 단일 원인은 확정하지 않았으며, 이 확인을 live 추론 성공으로 표현하지 않았습니다.

Yield-BERT와 DRFP는 학습 범위와 대상 반응 차이 때문에 Metoprolol 특허 수율을 예측했다고 보고하지 않았습니다. EPI Suite 값은 estimate로 표시하고 특허 실험값 및 독립 문헌·공급자 자료와 구분하였습니다. Solar Pro 4 high/max 비교 응답이 SynthEx offline demo와 live inference의 차이를 누락한 경우에는 고정 검증표에서 이를 확인하고 Skill의 필수 항목으로 추가하였습니다. 이는 검증된 중요한 누락이며, 근거 없이 환각이라고 부르지 않았습니다.

Word COM PDF 내보내기는 테스트 문서에서 시간 내 완료되지 않았으나, 원인은 확인하지 못했습니다. Edge headless 렌더러로 대체하여 synthetic fixture에서 구조 이미지·표·화학 기호와 페이지 수 검사를 수행하였습니다. Discovery Studio의 기능 범위는 단백질 residue 접근성으로 확인하여 소분자 접근성 계산으로 과장하지 않았습니다. 저장된 캡처의 실제 확장자가 `.png.png`였음을 확인해 원본을 보존하고 정식 확장자의 사본과 보고용 crop을 별도로 만들었습니다. crop 과정의 Pillow API 오류와 CPK 테두리 문제는 코드 보정 후 다시 확인하였습니다.

Clean clone에서 MOPAC 원본 해시 검사가 줄바꿈 차이로 실패하였습니다. Windows Git의 `core.autocrlf=true`가 원인이었고 `.gitattributes`에서 MOPAC 원시 출력의 텍스트 변환을 비활성화하였습니다. 수정된 clean clone에서 RDKit/FreeSASA 산출물 두 개가 원본과 같은 SHA-256으로 재현되었습니다.

선행 실패에서는 OpenCode가 manifest 검증 후 `check_numbers.py`를 `--report`와 `--dir` 없이 호출하였습니다. 해당 OpenCode 도구 실행은 exit 1이었고, 독립 argparse 검사는 필수 인수 누락 시 exit 2를 반환하였습니다. 이후 통합 `finalize_report.py`가 보고서 파일 확인, 필수 인수 전달, DOCX·PDF 변환, 패키지 검사 순으로 실행하도록 보완되었습니다. 후속 사용자의 Solar 보고서는 생성되었고 형식 validator는 통과했으나, 의미 기반 수치·화학 검토에서 내용 오류가 발견되어 재생성이 필요합니다. 이 Codex 작업에서는 추가 Solar 호출을 하지 않았고 보고서 본문을 수정하지 않았습니다.

## ⑤ Skill 수정 내용 및 사용자의 기여

처음에는 교수님 예시의 프로젝트 구조와 요구 형식을 참고하여 Skill, 실행 코드, 결과 manifest를 구성하였습니다. 교수님 예시의 Propranolol 출력은 Metoprolol의 실행 결과로 사용하지 않았습니다. 이후 여섯 모델의 공식 저장소 주소·커밋, 실행 환경, 입력·출력, 가중치 및 실제 실행 상태를 정리하고, 모델 결과와 특허 실험값을 구분하도록 Skill을 보완하였습니다.

reasoning 비교에서 확인한 SynthEx 설명 누락을 Skill에 반영하였고, Solar Pro 4 max 실행 명령과 소규모 실험의 한계를 명시하였습니다. 최소 프롬프트만으로 물질명이 주어지지 않으면 evidence manifest의 기본 대상 Metoprolol을 선택하도록 하였으며, 다른 물질이 명시되면 Metoprolol 근거를 재사용하지 않도록 지침을 추가하였습니다.

최종보고서 실행 실패 후에는 `check_numbers.py`의 필수 인수를 확인하고, 존재하지 않는 Markdown을 검증하거나 변환하지 않게 하였습니다. 새 통합 실행 코드는 보고서 파일 확인, 숫자 근거 검사, DOCX 변환, Edge PDF 렌더링, DOCX/PDF 검증, 실제 20쪽 제한 확인 순으로 실행합니다.

저는 Metoprolol을 최종 분석 대상으로 확정하였습니다. WSL2 Ubuntu 설치와 사용자 계정 설정, Ubuntu 내 sudo 인증 및 Docker Engine 설치를 직접 완료하였습니다. Discovery Studio 등록·설치 후 SDF를 열고 두 시각화 이미지를 저장하였습니다. Solar 비교 실험과 GitHub push는 요청에 따라 승인하였습니다. Codex 에이전트는 분석 코드·Skill·검증·기록 작업을 수행하였습니다. 제가 직접 코드를 작성한 범위와 코딩 에이전트 숙련도는 별도 자기평가란에 사실대로 표시해야 합니다.

## ⑥ 학습 성찰 초안

이번 프로젝트에서는 AI가 제시한 경로와 점수가 실제 합성 결과나 수율을 의미하지 않는다는 점을 확인하였습니다. 모델이 출력한 경로는 반응물 가용성, 원자 균형, 특허 사례 및 실험 조건을 사람이 다시 확인해야 하는 가설로 다루었습니다. 전공 지식을 바탕으로 온도 단위가 확인되지 않은 결과를 해석하지 않고, 학습 범위가 다른 수율 모델의 출력을 Metoprolol의 예측값으로 사용하지 않았습니다.

특허에 기록된 실험 수율, 별도 benchmark 예측, 모델의 순위 점수, EPI Suite 추정값은 서로 다른 자료라는 점을 표와 설명에서 분리하였습니다. Discovery Studio의 3D 이미지는 구조 시각화 근거로, RDKit/FreeSASA 값은 정적 표면 노출 지표로 제한하여 해석하였습니다. 출처, 실행 커밋, 환경, checkpoint와 해시를 남기는 과정이 결과의 재현성과 신뢰도를 확인하는 데 필요하였습니다.

Skill은 반복 작업의 입력·출력·검증 순서를 정리하는 데 도움이 되었지만, Skill이나 manifest 검사를 통과했다고 과학적 해석과 보고서 파일 작성까지 자동으로 성공하는 것은 아니었습니다. 실제로 최종 보고서 시도에서 필수 인수를 빠뜨려 후속 절차가 중단되었습니다. 따라서 코드 실행과 파일 생성 여부를 각각 확인하고, AI가 실행하지 않은 실험은 미실행으로 표시하는 절차를 추가하였습니다. 제 개인적인 감정이나 경험은 이 초안에 포함하지 않았으며, 제출 전에 실제 경험과 일치하는 부분만 남기겠습니다.

## ⑦ 코딩 에이전트 숙련도 체크 및 최종 확인

아래 체크는 프로젝트에서 에이전트가 한 작업이 아니라 본인이 직접 수행할 수 있는 정도를 확인한 뒤 표시하겠습니다.

- [ ] 코딩 에이전트를 설치하고 실행할 수 있습니다.
- [ ] 서로 다른 모델과 하네스 연결 방식의 차이를 설명하고 필요한 모델을 선택할 수 있습니다.
- [ ] GitHub의 프로그램/저장소를 요청된 범위에서 가져올 수 있습니다.
- [ ] 프로그램의 실제 실행 결과와 오류를 로그/근거로 확인할 수 있습니다.
- [ ] Skill을 직접 작성·수정하고 실행 결과로 점검할 수 있습니다.

기본정보(이름/학번/분반): [사용자 직접 입력]

최종 보고서 보완사항: Solar Pro 4 max 생성물은 `report/metoprolol_final.md`, `.docx`, `.pdf`에 존재합니다. 내용상 중대한 오류를 Skill에서 보완한 뒤 사용자가 OpenCode에서 재생성해야 합니다. 재생성 후 숫자 근거·화학 정체성·실행 상태·공식 모델 URL을 다시 감사하고, 파생 파일 및 20쪽 제한을 재검증해야 합니다. 생성 세션의 확인된 사용량은 입력 206,842, 출력 14,927, reasoning 6,799 tokens이며 OpenCode 표시 비용 $0.3280278, 약 315.948초였습니다. 전체 호출 수에 대한 별도 provider telemetry는 확인하지 못했습니다.

본인 확인/날짜: [사용자 직접 입력]

서명: [사용자 직접 서명]

## ⑧ 최종 보고서 생성 및 내용 감사 추가 기록

사용자는 OpenCode 1.19.6에서 Solar Pro 4(max)를 선택하고 “skill/ 폴더의 지침에 따라 최종 보고서를 작성해 줘.”라는 최소 프롬프트를 입력하였습니다. 최종 보고서 생성은 약 315.948초(5분 16초) 걸렸습니다. OpenCode에 기록된 사용량은 입력 206,842 tokens, 출력 14,927 tokens, reasoning 6,799 tokens, cache-read 3,998,400 tokens, 표시 비용 $0.3280278이었습니다. 별도의 provider 요청 횟수와 실제 청구 금액은 확인하지 못하였습니다.

생성된 파일은 `report/metoprolol_final.md`, `report/metoprolol_final.docx`, `report/metoprolol_final.pdf`입니다. DOCX/PDF 패키지 검증 결과 PDF 12쪽, 그림 4개, 표 21개, 문단 178개였고 validator는 통과하였습니다. 이는 파일 구조와 분량 검증이며 과학적 내용의 정확성을 보증하지는 않습니다.

보고서 숫자 검증기는 235개 숫자 중 183개를 근거 검색 실패로 표시하였습니다. 표시된 숫자를 같은 숫자가 자료에 있는지만 보지 않고 모델 raw output·특허·MOPAC·EPI Suite·benchmark 기록에서 의미, 단위, 물질, 반응 단계와 함께 대조하였습니다. 다수는 절 번호·명령 인수이거나 evidence 폴더 범위와 부호/쉼표 처리 한계로 표시된 것이었고, 원천 자료 대조에서 수치 불일치는 찾지 못하였습니다. 다만 검사기의 exit 1을 통과로 처리하거나 우회하지 않았습니다.

내용 검토 중 중대한 오류를 발견하였습니다. 경로에 표시된 `O=C(OO)c1cccc(Cl)c1` 구조를 보고서가 “chloroacetic acid peroxide”라고 불렀지만, 구조는 chloroperoxybenzoic acid 계열과 일치합니다. 보고서에는 OpenCode에서 추론을 하지 않았다는 설명과 최종 PDF가 아직 렌더되지 않았다는 오래된 상태 문장이 남아 있었고, 여섯 모델의 공식 저장소 URL도 빠졌습니다. 따라서 형식 검사는 통과하였지만 제출 가능한 내용은 아니라고 판정하였습니다.

본문 문장은 직접 수정하지 않았고 추가 Solar API 호출도 하지 않았습니다. 구조와 이름 확인, 공식 저장소 및 원문 링크, 현재 파일 상태를 확인하는 규칙을 Skill에 보완하였습니다. 사용자는 수정된 Skill로 Solar Pro 4 max 보고서를 다시 생성한 뒤 같은 항목을 재검토해야 합니다. 학습 성찰에는 AI가 구조 이름을 잘못 붙인 사례를 전공 지식과 원자료로 확인해야 하는 이유로 활용할 수 있지만, 개인적인 감정이나 경험은 본인이 실제로 느끼고 경험한 내용만 추가해야 합니다.

현재 생성물 해시, 검증 결과와 미해결 내용은 `logs/final_report_quality_audit_2026-12-16.md`에 기록하였습니다. HACL 양식의 기본정보, 체크박스 자기평가, 최종 확인란과 서명은 사용자 본인이 확인하고 작성해야 합니다.
