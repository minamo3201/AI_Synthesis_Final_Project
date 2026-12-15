# PROGRESS.md

Updated: 2026-12-16 (Asia/Seoul)

## Current status

The user confirmed Metoprolol free base (unspecified stereochemistry) as final analysis target. Work continued through report preparation; final Solar Pro 4 generation remains explicitly prohibited. No paid API, account registration, personal data, admin action, system restart, or remote push has yet occurred in this continuation.

## Verified completed work

- Reused all existing AiZynthFinder/ASKCOS/Parrot/MOPAC results. AiZynthFinder 4.4.1: four route candidates; top path 3 steps, 4/4 leaf precursors labeled in stock, all reaction classes unrecognized. ASKCOS CPU actual two-step requests returned 10 ranked conditions each; Parrot CPU returned 15 ranked conditions each. Ranking scores are not yields.
- US6252113B1 working example rechecked directly: first step NaOH added over 3 h while heating from about 50 to 60 ?C, one more hour stirring and vacuum distillation; intermediate yield 80% theory and 98% GC purity. Epoxide/isopropanol/isopropylamine 3?6 eq at reflux 2?5 h; Metoprolol base about 95% theory and 96% purity. These are patent experimental values.
- EPI Suite Web beta MPBPWIN v1.44 actual HTTP 200 estimate for neutral Metoprolol: selected MP 116.1546 ?C (Joback 152.5300, Gold/Ogle 97.9669, mean 125.2485), selected BP 362.4402 ?C, selected VP at 25 ?C 2.8772e-7 mmHg. Raw JSON/hash/header/API health are in `results/epi_suite_metoprolol/`. API declared degraded request handling despite this successful estimation. Values are screening estimates, not measured salt/polymorph properties.
- Existing MOPAC optimized 44-atom geometry was exported to `results/metoprolol/figures/metoprolol_mopac_pm7_geometry.sdf` and 3D PNG. This reuses existing `.out`; no new quantum calculation. It is not Discovery Studio or substrate-accessibility evidence.
- Discovery Studio Visualizer remains not installed/run because the official free download requires a registration form; no account or personal data was submitted.
- Pi 0.73.1 via direct CLI and Feynman 0.5.85 were installed to ignored `.venv/harnesses`; Feynman doctor with telemetry disabled reports Pi runtime ok but zero authenticated providers/models. Pi RPC `get_commands` lists `skill:synthesis-report` from `.agents/skills`; OpenCode 1.19.6 also lists the canonical Skill. Harness skill discovery passed; LLM inference across OpenCode/Pi/Feynman was not run due no provider and no login.
- Added `prepare_target.py`, `render_mopac_geometry.py`, `validate_report_package.py`, a clean Python lock and local harness lock. An Aspirin input-only smoke confirms a second molecule is accepted; all its model statuses remain `not_run`. This is intake validation, not model prediction.
- Fresh `.venv/repro-pipeline` passed `pip check`, Aspirin input preparation, Metoprolol evidence rebuild (7 checks), and MOPAC coordinate export. No source model was rerun.
- Supporting Markdown converted to DOCX, reopened, and verified with 1 table/2 embedded figures. PDF validator passed one-page fixture and rejected a 21-page fixture (20-page limit). Test PDFs and docs were stored under ignored `.venv/`. No final DOCX/PDF was generated; no final PDF renderer was found.

## Model target statuses

| Model | Metoprolol status | Limitation |
|---|---|---|
| AiZynthFinder | actual CPU route success | unrecognized reaction classes; stock labels are assumptions; route score is not yield |
| SynthEx | not_run | offline demo is simulated; configured Gemini 3.1 Pro Preview has no free API tier and needs credential |
| ASKCOS | actual CPU inference success, two reactions | raw units partly unknown; condition ranking score is not yield |
| Parrot | actual CPU inference success, two reactions | condition ranking score is not yield |
| Yield-BERT | target prediction not_run / inapplicable | available checkpoint is Buchwald?Hartwig HTE; separate benchmark only |
| DRFP | target yield not_run / inapplicable | official AZ benchmark separate; fingerprint alone is not a yield |

Full versions, commits and evidence paths: `results/metoprolol/model_versions.json`, `results/metoprolol/normalized/evidence_index.json`.

## Remaining work and gates

1. Finish project docs/log update and local commit.
2. Enumerate exact push file set, sizes, secrets/sensitive patterns and `.gitignore` behavior; test GitHub write permission without exposing credentials. Push only if checks pass, then verify remote SHA. User conditionally authorized this.
3. Final DOCX/PDF still requires Solar Pro 4 and its explicit approval; current user instruction forbids calling it. PDF page limit validator is ready but needs a rendered PDF.
4. If further harness inference is required, an approved model/provider and login would be needed. If Discovery Studio is required, the user must complete its official download registration flow.
5. Final score coverage/status is recorded in `report/score_coverage_audit_2026-12-16.md`; evidence and residual blockers are in `report/additional_analyses_and_harness_review_2026-12-16.md`.

See `PROJECT_PLAN.md` for phase status and `logs/continuation_2026-12-16b.md` for this continuation's command outcomes, failure causes, and repairs.
