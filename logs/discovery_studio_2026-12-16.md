# Discovery Studio Visualizer 및 반응 부위 접근성 작업 로그

- 일자: 2026-12-16 (Asia/Seoul).
- 작업 경로: project root `AI_Synthesis_Final_Project`.
- 사용자 보고: Discovery Studio Visualizer 등록·설치 완료, 기존 MOPAC SDF 열기 성공, Ball and stick/CPK 시각화 수행.
- 이 작업에서 Solar API, 유료 API, 사용자 계정/비밀번호, 관리자 권한 변경, 재부팅은 사용하지 않았다. MOPAC도 재실행하지 않았다.

## 설치 정보 확인

- Windows uninstall registry를 읽어 `BIOVIA Discovery Studio 2025 Client`, DisplayVersion `25.1.0`, publisher `Dassault Systèmes`, install path `C:\Program Files\BIOVIA\Discovery Studio 2025\`를 확인했다.
- 설치 파일 `share/PluginDescriptors/Mdm3dPlugin.xml`은 `Structure > Solvent Accessibility`에 대해 “protein structure” 및 residue 접근성을 요구한다고 명시한다. 소분자 reaction-site SASA 메뉴로 전용된다고 볼 근거는 찾지 못했다.
- 공식 제품 기능 페이지는 Perl scripting 및 protein residue solvent-accessibility 기능을 설명한다: <https://www.3ds.com/products/biovia/discovery-studio/visualization>. 공식 기능 Q&A는 계산 결과가 total molecule SAS와 amino-acid/residue SAS로 기록된다고 설명한다: <https://3dswym.3dexperience.3ds.com/post/biovia-drug-discovery-development/info-solvent-accessible-surface-area-calculation_-rX-U73qQs6mvM8no-qthw>.
- 본 작업에서는 DS scripting protocol을 실행하지 않았다. 사용자가 이미 DS 내에서 두 표현으로 이미지를 저장했으므로, GUI 결과를 덮어쓰는 재실행은 하지 않았다. small-molecule geometric accessibility를 계산하는 검증된 DS Visualizer task를 현지 설치파일/공식 자료에서 확인하지 못했다.

## 이미지 검사와 수정 과정

1. 사용자가 지정한 `metoprolol_DS_ball_stick.png`, `metoprolol_DS_CPK.png`는 존재하지 않았다. 실제 폴더에는 `.png.png` 확장자로 저장되어 있었다.
2. 두 원본을 이미지 파일로 열어 검증했다. `metoprolol_DS_ball_stick.png.png`: PNG 1413×606, 52,925 bytes, SHA-256 `7f043b16e6d4aff205440cfe463444493e6c7f11073e35d1397aead7b03a286d`. `metoprolol_DS_CPK.png.png`: PNG 1408×622, 73,958 bytes, SHA-256 `b40c7809da1fa625f68526afb6d25cb76952d7deadd6f9c3855ae39b6298d669`.
3. `.png` 확장자가 하나인 표준명 파일을 바이트 단위로 복사했다. 두 복사본 SHA-256이 원본과 일치한다.
4. 첫 crop 스크립트 시도는 `PIL.ImageChops.grayscale` API가 없어 실패했다. 올바른 `PIL.ImageOps.grayscale`로 변경해 재실행했다.
5. Ball-and-stick crop은 화면 분자 pixel bbox `(428,189,985,423)`에 여백을 더해 557×234로 생성했다. CPK 이미지에는 상단 흰 1-pixel 캡처 경계가 전체 가로 bbox를 오염시키는 문제가 있었다. 모든 변환은 원본과 표준명 복사본을 보존한 채 10-pixel 외곽을 먼저 제외하고 내부 분자 bbox를 검출해 601×277 crop을 생성했다. 두 crop은 다시 PNG decode/verify했고 눈으로 분자 전체가 보이는지 확인했다.

## 기존 PM7 좌표 기반 정적 반응부위 SASA proxy

- 사용 명령: `.venv/repro-pipeline/Scripts/python.exe skill/synthesis-report/scripts/analyze_reactive_site_accessibility.py`
- 실행 결과: exit 0; 4개 분자; MOPAC output 해시 및 좌표 원자 순서 확인 통과; 각 molecule의 기존 geometry를 DS에서 열 수 있는 SDF로 내보냄; MOPAC 계산 실행 없음.
- RDKit 2023.09.6 FreeSASA, 명시적 Bondi-like radii, 1.4 Å probe, 각 분자 하나의 중성 기체상 MOPAC PM7 optimized conformer를 사용했다.
- site SASA: phenolic O 33.273 Å²; epichlorohydrin chloromethyl C 2.057 Å²; glycidyl ether의 덜 치환된 epoxide C 13.002 Å²; isopropylamine N 14.185 Å². 분자별 원자 종류/반지름/conformer 차이로 직접 반응성 순위를 만들지 않는다.
- 이것은 DS 계산이 아니며 반응물간 접근각, transition state, 반응속도, regioselectivity, 용매/분자 ensemble, 수율을 예측하지 않는다. 결과 JSON/CSV/SDF는 `results/metoprolol/reactive_site_accessibility/`에 있다.

## 프로젝트 반영 및 검증 예정

- DS 이미지 상태를 `results/metoprolol/normalized/evidence_index.json`에 `success_visualization_only`로 기록했다.
- 별도 RDKit proxy를 `success_static_sasa_proxy`로 분리했다.
- 상세 결과는 `results/metoprolol/discovery_studio_visualizer_analysis.md`; canonical 지침은 `skill/synthesis-report/SKILL.md`; Solar evidence manifest는 `skill/synthesis-report/inputs/solar_report_evidence_manifest.json`에 반영했다.
- Verification: `validate_report_inputs.py` exit 0, 59 linked/required paths, missing 0, errors 0; all final report outputs still absent. `audit_skill_requirements.py` exit 0, 13/13; Solar API call count 0. Python `py_compile` exit 0. All four exported DS-review SDFs load through RDKit with expected atom counts 23/10/13/31.
- No dataset or model runs repeated. The non-empty-output guard for the SASA runner prevents accidental overwrite on a duplicate run.
- An initial crop helper used nonexistent `ImageChops.grayscale`; it stopped without changing the sources. The corrected helper uses `ImageOps.grayscale`. A one-pixel white strip in the CPK screenshot initially expanded the detected region; excluding the outer capture edge fixed the report crop. Both original files remain unchanged.
- First staged `git diff --check` found trailing spaces in RDKit-generated SDF property headers. The runner now trims line-end whitespace only; normalized derived SDFs were re-parsed through RDKit with expected atom counts 23/10/13/31.
- Final pre-push staged scan: 22 files, aggregate 468,176 bytes, largest 73,958 bytes. No `models/`, `reference/`, `.venv/`, credential-path, private-key/token pattern, user-profile path, or >5 MB file. `git diff --cached --check` passed. Origin is the existing AI_Synthesis_Final_Project GitHub repository; no Data Mining repository paths are present.
- Local commit `79ca548` (`Add Discovery Studio visual analysis evidence`) was created. `git push --dry-run origin main` and actual `git push origin main` succeeded. `git ls-remote origin refs/heads/main` returned `79ca54862b0d9243b2b36fa277f40bedaae54874`, matching local HEAD; worktree was clean after push.
