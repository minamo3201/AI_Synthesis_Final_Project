# 추가 분석 및 하네스 검토

작성/갱신: 2026-12-16. 이 파일은 준비·분석 기록이지 최종 제출 보고서가 아니다. Solar Pro 4를 호출하지 않았다.

## EPI Suite MPBPWIN 물성 추정

EPA EPI Suite 안내는 desktop v4.11 기술 문제와 web beta 안내를 제공한다. 이번에는 public EPI Suite Web beta `physicalProperties` endpoint를 사용했다. API key/로그인/개인정보는 사용하지 않았다. Metoprolol 요청과 batch 7건이 HTTP 200으로 응답했다. 모든 응답에 `selectedValue.valueType=ESTIMATED`, `experimentalValues=[]`였다. 따라서 batch의 값은 model estimates이며, 측정값 비교는 별도 공신력 자료를 사용했다. 개별 raw JSON, response headers, metadata, SHA-256은 `results/epi_suite_route_materials/`에 있다. runner는 `skill/synthesis-report/scripts/run_epi_suite_batch.py`이며 CSV 기반으로 재현 가능하다.

| 물질 (입력 기준) | EPI 추정 MP °C | 비교 가능한 문헌/상용 규격값 | EPI 추정 BP °C | 비교 가능한 문헌/상용 규격값 | 판단 |
|---|---:|---:|---:|---:|---|
| 4-(2-methoxyethyl)phenol | 47.05 | 공급자 TCI: 41–45 °C 범위, reference 42 °C | 248.39 (보통 끓는점 추정) | TCI: 125 °C / 3 mmHg. 압력이 달라 직접 비교 불가; 상압 실측값은 확인되지 않음 | MP 추정은 대략 근접. 상압 BP 검증은 미확인 |
| Epichlorohydrin | −58.39 | 캐나다 정부 평가: −57.2~−57.26 °C; 다른 문헌에서 −48 또는 −26 °C도 보고되어 polymorphic/출처 차이를 단순 평균하지 않음 | 123.37 | NIST phase data 389.2–390 K = 약 116.1–116.9 °C; 캐나다 평가 115.2–117 °C | MP 근접; BP 약 +6~8 °C 높게 추정 |
| Metoprolol glycidyl ether 중간체 | 67.46 | 측정 MP 미확인 | 289.15 | 측정 상압 BP 미확인. 특허는 ≤190 °C, ≤20 mmHg에서 제품을 증류·수집한다고 기록하지만 이는 정상 비점 측정값이 아님 | EPI에 실험 대조값이 없음 |
| Isopropylamine | −83.69 | NIST T_fus 171.95 K = −101.20 °C | 47.27 | NIST normal BP 평균 306±2 K = 32.85±2 °C | MP 약 +17.5 °C, BP 약 +14.4 °C 편차; 정량 예측으로 사용 부적절 |
| Isopropanol | −89.16 | NIST T_fus 185.75 K = −87.40 °C | 66.97 | NIST normal BP 355.5±0.4 K = 82.35±0.4 °C | MP 차 약 −1.8 °C, BP 약 −15.4 °C 편차 |
| Water | 146.26 | 물의 표준 융해점 0 °C; triple point 273.16 K (0.01 °C) | 439.86 | NIST normal BP 373.17±0.04 K ≈100.02 °C | 두 값 모두 물성상 명백히 부적절; API 입력/구조는 받았지만 모델 범위 밖 실패로 취급 |
| Methanol | −101.00 | NIST T_fus 176±1 K = −97.15 °C | 39.35 | NIST normal BP 337.8±0.3 K = 64.65±0.3 °C | MP 약 −3.9 °C, BP 약 −25.3 °C 편차 |
| Metoprolol neutral free base | 116.15 (selected; Joback 152.53, Gold/Ogle 97.97, mean 125.25) | 이 감사에서 동일한 neutral free-base form의 신뢰할 수 있는 MP 측정값을 채택하지 못함. salt/solvate 값은 비교 불가 | 362.44 | 같은 form의 검증된 상압 BP 자료 미확인 | API estimate; service degraded 경고 유지, 실험 물성 주장 금지 |

문헌 reference: [NIST Epichlorohydrin phase data](https://webbook.nist.gov/cgi/cbook.cgi?ID=C106898&Mask=4), [Canada Screening Assessment for Epichlorohydrin](https://www.canada.ca/content/dam/eccc/migration/ese-ees/ba416aa1-1073-4ecc-9d5e-c3764a7a0e7e/batch2_106-89-8_en.pdf), [NIST Isopropylamine](https://webbook.nist.gov/cgi/cbook.cgi?ID=C75310&Mask=4), [NIST Isopropanol](https://webbook.nist.gov/cgi/cbook.cgi?ID=C67630&Mask=4), [NIST Methanol](https://webbook.nist.gov/cgi/cbook.cgi?ID=C67561&Mask=4), [NIST Water](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7732185&Mask=4), [IAPWS water properties](https://mail.iapws.org/relguide/fundam.pdf), [TCI 4-(2-methoxyethyl)phenol](https://www.tcichemicals.com/US/en/p/M1167), [EPA EPI Suite](https://www.epa.gov/tsca-screening-tools/epi-suitetm-estimation-program-interface).

Source quality caveats: NIST Chemistry WebBook compiles primary literature measurements and reports method/reference for several phase transitions. Canada screening assessment reports epichlorohydrin values with cited references. TCI is a supplier specification/reference value, not a peer-reviewed primary measurement. Intermediate values are explicitly unknown. The water result demonstrates that an HTTP-successful estimate may be chemically implausible. Do not automatically select a phase from the API for any substrate. Confirm measured data, identity, pressure, salt/solid form, and method before process use.

### Process relevance (not a condition recommendation)

- Patent working example Step 1 starts near 50 °C, adds aqueous 50% NaOH over 3 h while warming toward 60 °C, holds about 1 h, then phase separates/washes and distills the glycidyl ether at up to 190 °C and up to 20 mmHg. 4-(2-methoxyethyl)phenol’s seller-reported MP (~41–45 °C) means it is above its melting interval at the reported reaction temperature, whereas at room temperature it may be solid. EPI selected MP is 47.05 °C; close enough only for coarse consistency, not form/solubility proof. Epichlorohydrin remains liquid at 50–60 °C and its literature normal BP (~116–117 °C) is above that reaction temperature. Aqueous NaOH, washing, phase separation, and vacuum distillation are explicitly patent operations; EPI BP alone does not choose them.
- Step 2 uses excess isopropylamine (3–6 equivalents) with isopropanol at reflux for 2–5 h. NIST normal boiling point for pure isopropanol is ~82.35 °C; a reacting mixture's reflux temperature can differ, so this is not an observed reactor temperature. Isopropylamine’s normal BP ~32.9 °C makes its excess/retention/venting physically relevant, but do not infer equipment or safety design from this simplified comparison. The prior ASKCOS raw temperature unit was not independently confirmed; don't interpret its 56.46 raw value as °C or compare it to solvent boiling points.
- Isopropanol is the patent solvent; methanol is only a model-ranked alternative. NIST methanol normal BP (~64.65 °C) differs from isopropanol, but boiling point alone cannot establish reaction rate, selectivity, safety, or suitability. No substitution is recommended from this property table.
- Patent workup removes/concentrates volatile material, partitions with water and isobutyl methyl ketone, acidifies to pH 4–6, basifies aqueous phase to pH 13, extracts again, evaporates organic solvent at ≤80 °C, dissolves in acetone and filters. These pH/phase/separation instructions come from the patent; EPI predictions were not used to validate them.
- For the glycidyl intermediate, EPI predicted BP 289.15 °C, but no same-form measured BP was found. The patent's high-vacuum distillation conditions cannot be used to assert a normal boiling point. Treat any EPI phase inference for this intermediate as unvalidated.

US6252113B1 source: [working example and claims](https://patents.google.com/patent/US6252113B1/en). Patent yields in that document are experimental reported values, separate from AI outputs.

## Discovery Studio Visualizer

- Status updated after the user completed registration and installation: BIOVIA Discovery Studio 2025 Client 25.1.0 is listed in Windows installed-app metadata. User reports opening the existing SDF and saving Ball and stick and CPK views; both actual PNGs have been validated. See `results/metoprolol/discovery_studio_visualizer_analysis.md` and `logs/discovery_studio_2026-12-16.md` for exact file identities, crop derivatives and procedure boundaries.
- The input `results/metoprolol/figures/metoprolol_mopac_pm7_geometry.sdf` is the existing 44-atom MOPAC PM7 gas-phase optimized conformer, not crystal/experimental structure. Visualizer use is classified as 3D visualization only. No DS small-molecule reaction-accessibility calculation was run.
- The installed `Structure > Solvent Accessibility` action describes protein-residue accessibility; this is not a validated small-molecule reaction-site score. A separate RDKit/FreeSASA single-conformer surface-exposure proxy was computed from existing PM7 outputs for the phenolic O, chloromethyl carbon, glycidyl epoxide carbon and isopropylamine N. It is explicitly not a Discovery Studio output or reaction-accessibility prediction; raw result and limitations are recorded in the dedicated analysis.

## OpenCode, Pi, Feynman harness reproducibility

### Current verification

- OpenCode 1.19.6 is installed in the user's npm global bin and project config `opencode.jsonc` points to `./skill`. `opencode debug skill` contains the canonical synthesis-report Skill. Model/provider credentials are not configured here. PowerShell execution policy blocks the `.ps1` shim, but `opencode.cmd` works.
- Node `v26.13.0`. `@mariozechner/pi-coding-agent@0.73.1` is installed in ignored `.venv/harnesses`; its RPC `get_commands` returned `skill:synthesis-report` from `.agents/skills/synthesis-report/SKILL.md`, which forwards to the canonical Skill. This verifies registration, not inference.
- Feynman `0.5.85` is installed in ignored `.venv/harnesses`. With telemetry disabled and local `FEYNMAN_HOME`, `feynman doctor` runs: Pi runtime OK, 1,693 supported models, zero authenticated providers/models, no default model, Pandoc missing, bash and Edge detected. Its doctor requires no credentials but a model request does. Skill-specific runtime load/inference has not been independently proven.
- Pi/Feynman create local auth/model files. They remain ignored. No OAuth/login/key was used. All three inference harnesses are `not_run` because no model provider is authenticated.

### Same Skill commands after the user configures an approved provider

PowerShell from the project root (these are prepared commands; do not run model inference until account/API credentials have separately been authorized):

```powershell
# OpenCode project Skill discovery; project config uses ./skill
& "$env:APPDATA\npm\opencode.cmd" debug skill

# Pi agent protocol can enumerate project skills without inference
$env:PI_CODING_AGENT_DIR = (Resolve-Path .agents).Path
$env:PI_OFFLINE = '1'
'{"type":"get_commands"}' | node .venv/harnesses/node_modules/@mariozechner/pi-coding-agent/dist/cli.js --mode rpc --no-session --no-tools

# Feynman diagnostics (no model call); interactive run requires a configured model
$env:FEYNMAN_TELEMETRY = 'off'
$env:DO_NOT_TRACK = '1'
$env:FEYNMAN_HOME = (Resolve-Path .venv/harnesses/feynman-home).Path
node .venv/harnesses/node_modules/@companion-ai/feynman/bin/feynman.js doctor
node .venv/harnesses/node_modules/@companion-ai/feynman/bin/feynman.js --help
```

For a fair comparison, feed the same name, SMILES, target constraints and canonical `skill/synthesis-report/SKILL.md` to each harness; save harness version/config hash, provider/model identifier, prompt/input hash, exact output and execution log. Keep tool permissions and network access equivalent. Do not store credentials in the repository. Since no Feynman CLI invocation producing a Skill run has been verified and no provider exists, this remains a user-assisted test rather than a passed comparison.

Official references: [OpenCode skills docs](https://opencode.ai/docs/skills/), [Pi documentation](https://github.com/badlogic/pi-mono/tree/main/packages/coding-agent), [Feynman repository](https://github.com/earendil-works/feynman).

## SynthEx and non-GitHub dependencies

- The checked-out SynthEx branch/commit and offline demo are documented in the model manifest. Demo checkpoint integrity is not live target inference. The current configured Gemini model path requires provider account/API credentials and paid service availability; no credential/payment was used. [Official Gemini API pricing](https://ai.google.dev/gemini-api/docs/pricing).
- A GitHub clone alone does not reproduce all results. Required external material includes model checkpoint/policy/template files and stock databases for AiZynthFinder; ASKCOS container/runtime and checkpoint assets; Parrot checkpoint and preprocessing vocabulary/data; Yield-BERT checkpoint/normalization data for its supported domain; DRFP benchmark dataset and a separately trained regressor if yield prediction is intended; MOPAC executable/version; EPI Suite Web beta network endpoint; harness provider access for model calls. Their known identities/hashes and machine paths are recorded under `logs/`, manifests, lock files and `model_versions.json`; materials excluded by license/size/secret policy must be separately fetched from official sources. No report should imply GitHub alone contains those private/large assets.
- The clean Python lock covers evidence preparation/render/validation tools, not the six model stacks. A full, clean-room, six-model, offline inference pipeline has not passed. Missing model weights, Docker/WSL setup, external API, or credentials must be surfaced by each model status rather than silently skipped.
