# Discovery Studio 및 반응 부위 접근성 검토

작성일: 2026-12-16. 대상: 사용자가 확정한 Metoprolol free base 및 특허의 두 단계 경로. 최종 보고서가 아니다.

## Discovery Studio Visualizer 사용 기록

- 설치된 제품(Windows uninstall registry): BIOVIA Discovery Studio 2025 Client, version 25.1.0, Dassault Systèmes, `C:\Program Files\BIOVIA\Discovery Studio 2025\`.
- 사용자가 기존 `results/metoprolol/figures/metoprolol_mopac_pm7_geometry.sdf`를 열고 Ball and stick 및 CPK 표현을 선택해 저장했다고 보고했다. 여기서는 설치 registry와 이미지 파일을 검사했지만 UI 조작 자체를 녹화하거나 재현하지는 않았다.
- SDF source identity: 4,122 bytes, SHA-256 `1b30ef1a8f8ea3a7a5b3d2d86f85b7258cd676a3dbd0135e9b2b31834a909376`, V2000, 44 atoms/44 bonds, neutral. MOPAC PM7 optimized isolated-molecule geometry, not experimental crystal structure.
- 사용자가 저장한 파일은 실제로 `metoprolol_DS_ball_stick.png.png` 및 `metoprolol_DS_CPK.png.png`였다. 둘 다 정상 PNG로 열리고 해상도는 각각 1413×606, 1408×622였다. 원본 파일은 변경하지 않았다. 요청된 `.png` 이름으로 원본과 byte-identical한 복사본을 만들었으며, 검은 캔버스 여백을 줄인 보고용 파생본도 별도로 만들었다.

| 이미지 | 저장 원본 | 원본/표준명 해상도 | 보고용 crop 해상도 | 범위 |
|---|---|---:|---:|---|
| Ball and stick | `results/metoprolol/figures/metoprolol_DS_ball_stick.png.png` | 1413×606 | 557×234 | 원본 좌표와 원자 연결을 시각화한 표현 |
| CPK | `results/metoprolol/figures/metoprolol_DS_CPK.png.png` | 1408×622 | 601×277 | 원자 반데르발스 구를 겹쳐 보이는 표현 |

표준 확장자 이름의 사본은 `metoprolol_DS_ball_stick.png`, `metoprolol_DS_CPK.png`; 여백 crop은 각각 `_report.png` 접미사를 사용한다. 원본과 별도다. 이미지 SHA-256 목록은 `logs/discovery_studio_2026-12-16.md`에 기록한다.

## 단순 시각화와 계산의 범위

1. **단순 3D 시각화 — 수행됨:** 기존 MOPAC 3D 좌표를 Ball and stick 및 CPK로 표시했다. 화학 결합이나 원자 크기를 설명하는 그림이다.
2. **정성적 입체 장애 검토 — 구조 기반 해석:** 반응 SMILES와 정적 구조에서 반응 원자 주변의 결합 수·치환도를 확인한다. 새 reaction geometry 또는 trajectory를 만들지 않았다.
3. **정량적 Discovery Studio 접근성 계산 — 미수행:** 설치된 Discovery Studio 2025 UI descriptor에서 `Structure > Solvent Accessibility`는 protein structure의 residue 접근성을 계산하도록 설명되어 있다. 소분자 반응 원자 접근성/충돌/활성화 장벽에 그 값을 적용하지 않았다. 해당 기능을 단백질용 SASA 명령과 혼동하지 않는다.
4. **보조 정량 표면 노출 지표 — 별도 도구로 수행:** 기존 PM7 coordinates에 대해 RDKit 2023.09.6 FreeSASA와 Bondi-like 원자 반지름, 1.4 Å probe로 단일 conformer per-atom SASA proxy를 계산했다. 이 결과는 Discovery Studio 산출물이 아니다. 보고서에서는 ‘정적 단일 구조의 원자 표면 노출 proxy’로만 부르고 반응 접근성·속도·선택성 값으로 취급하지 않는다.

| 물질 | 검토한 반응 부위 | 정성 구조 해석 | RDKit site SASA (Å²) | 해석 경계 |
|---|---|---|---:|---|
| 4-(2-methoxyethyl)phenol | phenolic O (친핵체) | OH는 방향족 탄소에 붙어 있고 두 ortho 위치에 별도 치환기는 없다. Phenoxide 형성 후 epichlorohydrin의 1차 chloromethyl 자리로 치환하는 특허 경로 기준에서 큰 ortho 차폐는 보이지 않는다. | 33.273 | 중성 phenol의 기체상 단일 구조 값; 실제 반응종 phenoxide의 표면값 아님 |
| Epichlorohydrin | Cl에 붙은 chloromethyl C (전기친화체) | chloromethyl은 1차 탄소이고, 생성물 경로는 Cl 치환 뒤 epoxide를 보존하는 모델이다. 실제 경로 선택은 조건 및 경쟁 epoxide 개환에 달려 있다. | 2.057 | 해당 C의 atom SASA; SN2 충돌 단면적이나 반응 장벽이 아님 |
| Metoprolol glycidyl ether 중간체 | 덜 치환된 epoxide C | epoxide의 두 탄소 중 말단 CH2가 치환도가 낮아 아민 개환에서 접근 방향이 덜 혼잡할 가능성이 있다. 이는 구조/메커니즘 기반 가설이다. | 13.002 | 고립된 중간체 conformer; 반응 복합체의 접근성 계산 아님 |
| Isopropylamine | primary amine N (친핵체) | 반응 원자인 N은 하나의 heavy-atom carbon에 붙어 있다. Isopropyl 가지의 인접 분기는 주변 공간을 일부 차지할 수 있으나 N 중심의 접근 가능성을 단일 그림만으로 판정하지 않는다. | 14.185 | 중성 아민의 단일 conformer; 용매화·양성자화·분자쌍 효과 없음 |

SASA 수치는 분자별 원자 종류와 radius에 영향을 받으므로 서로를 바로 ‘반응성 순위’로 비교하지 않는다. RDKit 계산은 확인 가능한 단일 기하 구조를 사용했으며 MOPAC를 재실행하지 않았다. 계산 명령:

```powershell
.venv/repro-pipeline/Scripts/python.exe skill/synthesis-report/scripts/analyze_reactive_site_accessibility.py
```

결과 CSV/JSON 및 Discovery Studio에서 열 수 있는 원래 좌표 SDF 사본은 `results/metoprolol/reactive_site_accessibility/`에 있다. source output SHA-256을 재검증하고 원자 순서가 SMILES와 맞는지 검사한다. 스크립트는 기존 비어있지 않은 출력 폴더를 덮어쓰지 않는다.

## 사용자에게 추가로 필요한 조작

현재 Metoprolol 두 시각화 이미지는 충분히 검증됐다. 다른 반응물이나 중간체를 Discovery Studio에서 직접 보려면 `results/metoprolol/reactive_site_accessibility/` 안의 SDF를 열고 해당 원자 표현을 확인하면 된다. DS built-in solvent-accessibility command는 protein residue용이므로 별도 입력이나 버튼을 눌러 소분자 정량 결과를 얻을 수 있다고 안내하지 않는다. 반응물 pair, transition state, conformer ensemble 접근성의 정량 분석을 추가하려면 force-field/solvent/반응 경로를 정의하는 별도 계산 도구와 검증이 필요하다.

## 공식 기능 근거

- Dassault Systems의 Visualizer 소개는 Perl scripting과 solvent accessibility를 제공한다고 설명하지만, solvent accessibility 항목은 protein residues용으로 기재한다: <https://www.3ds.com/products/biovia/discovery-studio/visualization>.
- BIOVIA의 기능 Q&A는 `Structure > Solvent Accessibility` 결과를 molecule SAS와 amino-acid/residue SAS로 설명한다: <https://3dswym.3dexperience.3ds.com/post/biovia-drug-discovery-development/info-solvent-accessible-surface-area-calculation_-rX-U73qQs6mvM8no-qthw>.
- 프로그램은 무료 Visualizer와 별도 유료 Simulation 기능의 구분을 둔다: <https://discover.3ds.com/biovia-discovery-studio-simulation>.

실제 시도·파일 검사·초기 crop script 오류 및 수정은 `logs/discovery_studio_2026-12-16.md`에 기록한다.
