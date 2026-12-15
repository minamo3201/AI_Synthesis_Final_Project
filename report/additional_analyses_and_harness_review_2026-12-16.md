# ?? ?? ? Skill ??? ?? ??

??: 2026-12-16 (Asia/Seoul). ??? ?? ??/??/????? ?? ????.

## EPI Suite MPBPWIN - ?? ?? ??

- Windows ????? EPI Suite 4.11? EPA ????? ?? ?? ??? ?? ???? ??, EPA? ?? ???? EPI Suite Web beta 1.0? ????. [EPA ?? ??](https://www.epa.gov/tsca-screening-tools/epi-suitetm-estimation-program-interface)
- ?? neutral Metoprolol free-base SMILES `COCCc1ccc(OCC(O)CNC(C)C)cc1`? `https://episuite.dev/api/submit?smiles=...&modules=physicalProperties`? ????. HTTP 200, MPBPWIN v1.44 ??? ???. ??/??/???? ??? ???. ?? response, headers, API service metadata, request/version/hash? `results/epi_suite_metoprolol/`? ????.
- Selected estimated MP 116.1546 ?C. Method values: adapted Joback 152.5300 ?C, Gold/Ogle 97.9669 ?C, arithmetic mean 125.2485 ?C. Selected estimated BP 362.4402 ?C; selected vapor pressure at 25 ?C 2.8772183e-7 mmHg. API structured selected MP matches the textual ?selected? line; the other method estimates are reported separately.
- The API health metadata marks the service `degraded` and `requestHandling.healthy=false`, while `estimationAvailable=true`; this estimate succeeded, but the service warning is retained. EPI values are screening estimates, not measured data. Neutral free-base SMILES does not represent metoprolol succinate/tartrate, polymorph, or measured solid state. Do not use the estimate as physical proof. EPA describes EPI Suite as screening-level and says acceptable measured values should take precedence.

## Discovery Studio Visualizer

- The official free Visualizer download page explicitly requires completing a registration form. No form was submitted and no personal data/account was used. Thus no Discovery Studio installation, visualization, or reaction-accessibility run was performed. [Official download page](https://discover.3ds.com/discovery-studio-visualizer-download)
- Independently of Discovery Studio, existing MOPAC PM7 optimized Metoprolol coordinates were exported to `results/metoprolol/figures/metoprolol_mopac_pm7_geometry.sdf` and a heavy-atom 3D projection. The input is the already completed 44-atom MOPAC geometry, not a new calculation. The figure is not a Discovery Studio result, crystal structure, or substrate-accessibility score. This SDF can be opened in compatible molecular viewers if available.
- Free Visualizer is described as a viewing/basic-analysis product; official pages distinguish it from Discovery Studio Simulation. No docking, dynamics, or access-energy analysis was inferred from the Visualizer.

## OpenCode, Pi and Feynman

- OpenCode 1.19.6: `opencode debug skill` listed `synthesis-report` from the canonical `skill/synthesis-report/SKILL.md` path. Discovery was offline; no LLM was invoked. Actual model-backed Skill execution was not possible because zero providers are configured.
- Pi installed locally in ignored `.venv/harnesses` using Node 26.13.0/npm packages. The requested `@mariozechner/pi-coding-agent` package is 0.73.1; its current executable/core reports 1.10.0 (also the Feynman peer Pi runtime). `pi --mode rpc --no-session --no-tools --no-mcp --agent-dir .agents` with `PI_OFFLINE=1` returned `get_commands` including `skill:synthesis-report` at the project forwarding entry. This verifies skill discovery only. Pi reports no models/provider login; no model request was attempted.
- Feynman 0.5.85 installed in the same ignored local npm prefix. `FEYNMAN_TELEMETRY=off`, `DO_NOT_TRACK=1`, and project-local `FEYNMAN_HOME` were set. `feynman doctor` completed: Pi runtime ok, no authenticated providers/models, no default model, no account login, Pandoc unavailable. This is setup diagnostics, not Skill inference. Feynman-specific skill discovery was not independently confirmed. The project forwarding Skill exists under `.agents/skills/synthesis-report/`.
- A live same-prompt comparison across OpenCode/Pi/Feynman remains `not_run` because all require a configured inference model. No credential was collected and no account was created.

## SynthEx free inference review

- Current checkout defaults to Gemini `gemini-3.1-pro-preview`; source supports a model argument, but an alternate model/provider path was not validated. Google?s current official price table shows no free API tier for Gemini 3.1 Pro Preview and lists paid token pricing. Thus the configured SynthEx path cannot be called as a free API run. An alternate model still needs a supported API, a key/account, and compatibility validation. No live call occurred. [Official Gemini API pricing](https://ai.google.dev/gemini-api/docs/pricing)
- Existing offline SynthEx demonstration is simulated, not Metoprolol inference. It remains excluded from prediction evidence.

## Verification artifacts and limits

- `results/metoprolol/model_versions.json` records six repository commits and target-specific execution states. `results/metoprolol/normalized/evidence_index.json` links existing raw files without copying or changing them.
- MOPAC existing five-species output hashes/completion/gradient checks passed in `results/candidate_screening/metoprolol_evidence_validation.json`; no new MOPAC calculation was done.
- Pi/Feynman npm packages, local profiles, and ephemeral test files remain under ignored `.venv/`.
