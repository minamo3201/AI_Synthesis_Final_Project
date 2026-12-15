# MOPAC Metoprolol 단분자 계산

작성일: 2026-12-15 (Asia/Seoul). Metoprolol 최종 후보가 확정되었다는 뜻이 아니며, 보고된 값은 실험 합성 결과가 아니다.

## 방법과 실행

- MOPAC 23.2.6, conda-forge Linux build `he2a6e96_0`, Apache-2.0; Ubuntu 24.04.5 WSL2, CPU.
- 기존 `.venv/aizynthfinder`의 RDKit으로 SMILES에서 수소를 명시한 구조를 만들고 ETKDGv3 seed `20261215`로 3D conformer를 생성했다. MOPAC 입력 전 MMFF94s로 시작 기하를 완화했다.
- 각 중성 분자에 독립적으로 `PM7 PRECISE GNORM=0.1 THREADS=1` 기체상 Cartesian 최적화를 수행했다. 5개 작업을 순차 실행했고 모두 `* JOB ENDED NORMALLY *`로 끝났으며 최종 gradient norm이 0.1 이하이다.
- 입력, MOPAC `.out`/`.arc`, 명령 로그와 SHA-256은 `results/mopac_metoprolol/`에 보존한다. 입력 작성기: `skill/synthesis-report/scripts/prepare_mopac_metoprolol_inputs.py`; 집계기: `skill/synthesis-report/scripts/summarize_mopac_outputs.py`.

## 결과

| 종 | Hf (kcal/mol) | Gradient norm | HOMO (eV) | LUMO (eV) | Dipole (D) | 상태 |
|---|---:|---:|---:|---:|---:|---|
| Metoprolol (비지정 입체화학) | -124.68954 | 0.09361 | -8.786 | 0.246 | 4.011 | 정상 종료 |
| 4-(2-methoxyethyl)phenol | -71.04949 | 0.09726 | -9.019 | 0.008 | 0.348 | 정상 종료 |
| Epichlorohydrin | -25.12150 | 0.06998 | -10.784 | 0.506 | 3.211 | 정상 종료 |
| Isopropylamine | -15.25455 | 0.07571 | -9.290 | 3.591 | 1.681 | 정상 종료 |
| Metoprolol glycidyl ether intermediate | -74.01297 | 0.09558 | -8.672 | 0.389 | 0.911 | 정상 종료 |

기계 판독 요약: `results/mopac_metoprolol/summary.json`; 입력 manifest: `results/mopac_metoprolol/input_manifest.json`.

## 해석 한계

이 값들은 단분자의 PM7 계산 결과다. 서로 원자 조성이 다른 분자의 Hf를 서로 빼서 반응 에너지로 해석하지 않았다. 용매, 온도, 농도, 촉매/염기, 반응물 복합체, 전이상태 또는 activation barrier 계산은 포함하지 않았다. 따라서 산출물은 route feasibility, 선택성, 접근성, 끓는점/녹는점, 실험 조건, 수율을 입증하지 않는다. 입체화학이 지정되지 않은 Metoprolol 구조는 특정 거울상 이성질체의 계산으로 표현하지 않는다.

## 출처

- 공식 소스 및 conda 설치 예시: [OpenMOPAC GitHub](https://github.com/openmopac/MOPAC)
- 공식 Linux 설치 설명: [OpenMOPAC installer documentation](https://openmopac.net/download/installer/)
- Cartesian coordinate 형식: [OpenMOPAC Cartesian coordinate manual](https://openmopac.net/Manual/cart_coord.html)
- PM7 방법 키워드: [OpenMOPAC PM7 manual](https://openmopac.net/Manual/pm7.html)
