# Solar Pro 4 max 최종 보고서 품질 감사

- 감사일: 2026-12-16 (Asia/Seoul)
- 목적: 사용자가 OpenCode에서 생성한 최종 산출물의 파일 무결성, 형식, 숫자 근거, 과제 요구사항 및 제출 준비 상태를 검증
- 범위: 읽기·검증 및 Skill/프로젝트 로그 문서 갱신. 최종 보고서 본문은 수정하지 않았고, 추가 Solar API를 호출하지 않았습니다.
- 결론: 형식 검증은 통과했으나 중대한 내용 오류가 있어 **NOT READY**입니다.

## 1. 생성 파일 및 무결성

| 파일 | 존재 | 크기 | SHA-256 |
|---|---:|---:|---|
| `report/metoprolol_final.md` | 예 | 35,946 bytes | `182d4e7d708fb377bf8bbb8add47a82cc6ecddad5760257bb8792350776f3636` |
| `report/metoprolol_final.docx` | 예 | 236,404 bytes | `7b8d99cad14af03399ac8ec2b65c94ab8e737eaf40c7d93f8aa53a79bd063450` |
| `report/metoprolol_final.pdf` | 예 | 745,819 bytes | `e4040e852f1436d7cb47aaf1514a754e2e85e9bc5970052afbb3c5d3fb23073e` |

Markdown은 UTF-8로 읽혔고 대체문자(U+FFFD)는 발견되지 않았습니다. 이미지 참조는 모두 존재합니다. `validate_report_package.py --docx report/metoprolol_final.docx --pdf report/metoprolol_final.pdf --max-pages 20 --require-visuals` 결과: `passed=true`, PDF 12쪽, 이미지 4개, 표 21개, 문단 178개, 오류 0개. PDF는 12쪽 모두 텍스트를 포함하고 페이지 경계 밖으로 나가는 텍스트는 구조 검사에서 발견되지 않았습니다. 이미지 리소스는 해상도/배치 측면에서 확인되었습니다. Edge headless PDF의 전체 페이지 스크린샷은 PDF viewer 제한으로 픽셀 단위 전 페이지 육안 검토를 완료하지 못했으므로, 이를 완료했다고 주장하지 않습니다. 11쪽은 내용이 적지만 빈 페이지는 아닙니다.

## 2. 숫자 checker 결과와 의미 감사

실행한 명령:

```powershell
python skill/synthesis-report/scripts/check_numbers.py --report report/metoprolol_final.md --dir results/metoprolol
```

결과는 숫자 235개 검사, 183개 미발견, exit 1입니다. 이는 `results/metoprolol` 하위에서 숫자 문자열이 발견되는지 검사하는 제한된 presence checker 결과입니다. 의미, 부호, 단위, 대상 물질/반응 단계, 명령 숫자, 외부 evidence 경로를 제대로 구별하지 못합니다. 그러므로 183개를 183개의 과학적 오류로 세지 않았고, 반대로 checker exit 1을 성공으로 처리하거나 최종화 단계를 강제로 통과시키지도 않았습니다.

183개 표시는 보고서 occurrence 기준으로 다음과 같이 분류했습니다.

| 분류 | 개수 | 검토 |
|---|---:|---|
| 장/절/표 번호 | 22 | 과학적 근거 검사 대상 아님 |
| 명령, 과정, 제한값 | 8 | 실행 지침/페이지 제한 등의 숫자 |
| AiZynthFinder 경로 결과 | 3 | raw JSON/status와 의미 대조; 순위 점수는 수율이 아님 |
| ASKCOS/Parrot 조건 및 비교 | 26 | raw 응답/CSV와 수치, 반응 단계, score 의미 대조. 원 응답에서 단위 미확인인 값은 보고서도 미확인으로 표시 |
| 별도 yield benchmark 및 특허 요약 | 20 | Yield-BERT와 DRFP 결과는 별도 benchmark로, Metoprolol 예측이 아님을 확인 |
| 특허 조건/수율 | 9 | US6252113B1의 반응 단계별 조건, 보고 수율 및 순도 의미와 대조 |
| MOPAC | 31 | 다섯 분자에 대한 `summary.json` 값과 대조 |
| EPI Suite 및 측정 참고값 | 60 | 추정값과 참고 측정값을 분리하고 각 물질/물성/단위를 analysis/raw response와 대조 |
| Reasoning 비교 | 4 | 실행별 로그와 비교표의 사용량/점수 대조 |
| **합계** | **183** | 원천 자료 대조에서 수치 불일치는 확인되지 않았으나 presence checker는 실패 상태 |

근거 위치는 AiZynth 결과 `results/candidate_screening/metoprolol/`, ASKCOS `results/model_smoke_tests/askcos/`, Parrot candidate outputs, Yield-BERT/DRFP benchmark 폴더, 특허 원문 및 정리 자료, `results/mopac_metoprolol/summary.json`, `results/epi_suite_route_materials/`, reasoning run logs입니다. 특허 원문은 [Google Patents US6252113B1](https://patents.google.com/patent/US6252113B1/en)에서 검토했습니다. 검증기 정규식은 음수 부호를 누락할 수 있고 쉼표 구분 정수를 나눌 수 있어, 예를 들어 음수 ranking score를 절댓값처럼 표시할 위험이 있습니다. 이 한계는 `check_numbers.py` 성공을 뜻하지 않습니다.

## 3. 확인된 중대 내용 오류

1. **화학 구조명 불일치 — 중대.** `report/metoprolol_final.md` AiZynth 경로 설명은 `O=C(OO)c1cccc(Cl)c1`를 “chloroacetic acid peroxide”라고 부릅니다. 구조는 chloroperoxybenzoic acid 계열이며 chlorinated peroxybenzoic acid 구조입니다. 보고서의 이름은 원자 연결과 맞지 않습니다. 유사하게 생긴 “chloroacetic acid”와 혼동한 것으로 보이지만, 이는 오류 원인 추정일 뿐입니다. 경로 SMILES 및 모델 원본에서 구조를 확인했습니다. 수정 방법은 보고서 본문 직접 편집이 아니라 Skill에서 구조-이름 검증 후 Solar Pro 4 max로 재생성하는 것입니다.
2. **현재 실행 상태 오류.** 하네스 표/문단은 이 작업에서 OpenCode 추론 호출을 하지 않았다고 서술합니다. 실제 사용자는 OpenCode Solar Pro 4 max를 호출하여 보고서를 생성했습니다.
3. **산출물 상태 오류.** 재현 절차는 PDF가 아직 렌더되지 않았다고 서술합니다. 실제 PDF가 존재하고 12쪽 validator를 통과했습니다.
4. **과제 요구사항 누락.** 보고서에 모델별 GitHub/GitLab 공식 저장소 URL 6개가 직접 링크로 제시되지 않았습니다. commit/version과 실행 상태 상당 부분은 있으나 교수님이 요구한 공식 URL/재현 출처가 불완전합니다. 특허 링크는 보고서에 있으나 일부 물성 참고 자료는 직접 원문 링크가 부족합니다.
5. **오래된 재현 안내.** 보고서의 절차에는 수동 4단계 커맨드가 적혀 있고, 현행 `finalize_report.py` orchestration과 일치하지 않습니다. 또한 checker가 실패한 현재 상태에서도 통과 후 변환하는 것처럼 읽힐 수 있습니다.

이 오류들은 형식 validator가 검출하도록 설계된 범위가 아닙니다. 보고서 본문은 이 감사에서 편집하지 않았습니다. 중대한 화학 identity 오류와 상태·출처 오류로 인해 제출을 보류하는 판정입니다.

## 4. 교수님 요구사항 대조

| 요구사항 | 상태 | 근거/한계 |
|---|---|---|
| 물질 선정 및 입력 구조 | 부분 충족 | Metoprolol과 SMILES/구조를 제시했으나 선정 근거와 구조 정확성 외 부가 설명은 간결함 |
| 합성 경로와 화학 구조 | 부분 충족 | 그림/경로 포함, 그러나 AiZynth 단계의 peroxide 이름이 구조와 불일치 |
| 반응 조건 및 실험 수율 | 대체로 충족 | ASKCOS/Parrot 모델 순위와 특허 결과를 분리했으나 checker 실패 및 일부 근거 링크를 재검토해야 함 |
| 모델별 URL·버전·환경·실행법 | 미충족 | 버전/커밋/환경 일부 포함, 공식 6개 원 저장소 URL이 최종 문서에 직접 링크되지 않음 |
| 모델 실제 실행/미실행/한계 | 부분 충족 | SynthEx live 미실행, Yield-BERT/DRFP 부적용 등 구분은 있음. OpenCode 실행 여부는 잘못 기술 |
| 모델 예측과 특허 실험값 | 대체로 충족 | 특허 수율과 조건 순위/benchmark를 별도 분류함 |
| MOPAC, EPI, Discovery Studio, RDKit/FreeSASA | 대체로 충족 | 각각의 해석 한계를 기술. EPI는 추정값임을 명시 |
| reasoning 비교 | 부분 충족 | 4개 설정의 n=1 비교를 설명했으나 세션 당시 stale 상태 문구가 포함됨 |
| 하네스 재현성 | 부분 충족 | Pi/Feynman 실행 제약은 있으나 OpenCode 실제 실행 문장이 모순 |
| 그림·표·출처 | 부분 충족 | 구조/경로/추가분석 그림과 표 있음. 원 모델 URLs 및 일부 물성 원문 링크 부족 |
| 20쪽 제한 | 충족(형식) | PDF 12쪽, validator passed |
| GitHub 구조 및 재현성 | 부분 충족 | 파일/명령이 있으나 보고서의 최종 명령은 현행 통합 스크립트와 불일치 |
| HACL 로그 | 보완 중 | 근거/서술형 초안에 최종 생성 및 감사 결과 추가. 사용자 개인정보, 체크박스, 확인/서명은 사용자 작성 |

## 5. 최소 프롬프트 세션 사용량 및 실행 정보

- 사용자가 실제로 입력했다고 확인한 prompt: `skill/ 폴더의 지침에 따라 최종 보고서를 작성해 줘.`
- OpenCode 1.19.6, model `upstage/solar-pro4`, reasoning `max`.
- Session: `ses_d8249db71ffeLccnC5jP3sncez`.
- Input 206,842; output 14,927; reasoning 6,799; cache-read 3,998,400 tokens.
- OpenCode에 표시된 비용 `$0.3280278`; 이는 세션 telemetry 표시이며 최종 결제/청구 확인이 아닙니다.
- 시작/종료 timestamp 차이 315.948초(약 5분 16초), 사용자 보고 5분 15초와 일치하는 수준입니다.
- 별도의 provider request count는 확인할 수 없습니다. 이 감사 작업은 Solar API를 추가 호출하지 않았습니다.

## 6. Skill 개선과 후속 조치

`skill/synthesis-report/SKILL.md`에 다음 원칙을 추가/보강했습니다: 경로의 SMILES와 표시 이름을 원자/작용기 수준에서 대조, `Unrecognized` 반응은 따로 화학 검토, 여섯 원 모델 URL 및 직접 출처 링크 제공, 과거 preflight의 상태 문장을 복사하지 않고 현재 artifact를 확인, 숫자 checker는 presence 검사임을 명시하고 의미·단위·부호·대상까지 감사, checker 실패를 우회하지 않음. Solar Pro 4 reasoning 비교의 역사적 “보고서 미생성” 문장은 현재 상태를 확인하라는 과거 기록으로 명확히 했습니다.

사용자가 직접 다음을 수행해야 합니다: 수정된 Skill로 OpenCode에서 Solar Pro 4 max를 선택해 최소 프롬프트를 다시 실행하고, 새 Markdown을 원본과 구분해 확인한 뒤 올바른 최종화 절차를 수행합니다. 특히 화학 이름, OpenCode 실행 상태, PDF 생성 상태, 모델 URL 6개와 각 숫자의 의미·단위를 검토합니다. 추가 Solar 호출은 이번 작업에서 실행하지 않았습니다.

## 7. 형식 검사/잔여 한계

파일 크기·해시, UTF-8 Markdown, 문서 내 이미지/표/문단, PDF 실제 페이지 수와 텍스트 경계/이미지 리소스를 확인했습니다. PDF 전 페이지에 대한 픽셀 단위 육안 확인은 수행하지 못했습니다. 11쪽은 텍스트가 적으나 비어 있지 않고, 추출 텍스트에서 글자 대체/깨짐 표시는 확인하지 못했습니다. 이 제한 때문에 “모든 시각 요소를 픽셀 단위로 완전 검증”했다고 표현하지 않습니다.


## 8. 사전 재생성 보완 기록 (2026-12-16)

기존 Solar 산출물은 수정 전에 `report/archive/preaudit_2026-12-16/`에 그대로 보존했습니다. `archive_manifest.json`의 바이트 크기와 SHA-256을 원본 경로와 대조했고 세 파일 모두 일치했습니다. 이 사본은 HACL 수정 전후 비교용이며 제출용이나 과학적 근거가 아닙니다.

감사 지적에 대한 변경 사항:

- `chemical_identity_registry.json` 및 Skill에 이름-SMILES 같은 행 검증, 잘못된 별칭 차단, 새 종은 권위 있는 원자료와 구조 연결을 직접 확인하는 지침을 추가했습니다.
- `reaction_stage_crosswalk.json`과 Skill에서 역합성 `R1/R2/R3`, 특허 순방향 `F1/F2`, 조건 모델 단계 번호를 분리하고 AiZynth `R1→F2`, `R2→F1`, `R3→특허 단계 없음`을 명시했습니다. 검증되지 않은 allyl chloride → epichlorohydrin 제안은 실증 합성 경로로 쓸 수 없도록 했습니다.
- Skill의 6개 공식 URL/branch/full commit/version 요구와 stale 작업 상태 배제, 짧은 줄의 재현 명령, 숫자별 `〔근거: alias〕` 인용 요구를 보강했습니다.
- `validate_report_content.py`는 identity 행, 6개 소스 식별자, R/F crosswalk, R3 미검증 표시, 오래된 OpenCode/PDF 상태, 코드 fence와 긴/연결된 실행 줄을 fail-closed로 검사합니다.
- `check_numbers.py`는 evidence index를 따라 17개 alias와 관련 증거 61개 파일을 읽고, 인용된 원천에서 값뿐 아니라 단위/물리량, 물질, 반응 단계 맥락을 비교합니다. 인용 누락, 미등록 alias, 값/의미/단위/물질/단계 불일치 또는 모호성은 실패이며 우회/강제 통과 기능은 없습니다.
- `finalize_report.py`는 보고서 부재·빈 파일을 선행 차단하고 content audit → 수치 audit → DOCX → Edge PDF → 패키지 validator/20쪽 검증 순서를 고정합니다. fixture 단계에서 제출용 Markdown이 변경되지 않는 것을 SHA로 확인했습니다.

정적 content audit와 숫자 audit은 기존 보고서에서 의도적으로 실패합니다. 이름-SMILES 짝 누락, 공식 저장소 URL/버전/커밋 누락, 단계 구분 및 R3 상태 누락, 오래된 상태 문장, 재현 명령 렌더링, 수치 주장에 별칭 인용 없음은 새 Skill로 재생성해야 합니다. 이 실패는 325건의 과학적 오류를 뜻하지 않습니다. 각 수치 주장은 현 단계에서 원천을 따라가 검증할 인용이 없으므로 자동 통과가 불가하다는 뜻입니다. 이전의 183건 수동 분류 결과와 새 checker는 집계 정의가 다르므로 등치하지 않습니다.

fixture 테스트는 통과했습니다: 올바른 인용 수치 성공, 잘못된 물질/단위/단계 거부, 미인용 수치 거부, 정적 content 계약, 1쪽 DOCX/PDF 변환 및 패키지 검사, 기존 제출 Markdown SHA 불변 확인. 이는 fixture 전용이며 실제 Metoprolol 보고서가 통과했다는 뜻이 아닙니다. Solar API를 호출하지 않았고 보고서 본문을 수정하지 않았습니다.

**현재 판정:** Skill/코드의 재생성 준비는 통과했지만 현재 `report/metoprolol_final.*`는 이전 버전이며 제출 승인 상태가 아닙니다. 사용자가 OpenCode에서 Solar Pro 4 max를 다시 실행한 뒤 통합 finalizer를 실행해야 합니다.


### Final preflight counts after checker repair

The retained report produced 32 static-content findings and 325 uncited/unsupported numeric claims across 17 evidence aliases and 61 source files; the evidence manifest itself had zero errors. The old report was not modified. These are audit failures requiring regenerated prose with claim-level evidence, not 357 confirmed chemistry errors. validate_report_inputs.py checked 72 local paths with zero missing files. The fixture suite passed after correcting the fixture route-direction text and embedding its test image. The current Metoprolol report still has NOT READY status.


## Current-session authorization correction (2026-12-16)

This audit's earlier instructions for the user to start another Solar Pro 4 max run are historical and superseded. The user's exact short request now authorizes the active OpenCode Solar Pro 4 max session to author the corrected report and run local verification without another approval or separate session. Codex did not call Solar and did not edit report prose. See the current actor/authorization rule in AGENTS.md and SKILL.md.
