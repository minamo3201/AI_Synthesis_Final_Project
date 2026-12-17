# Final submission precision audit - 2026-12-17

- Read-only audit plus this log only. No report/Skill/script/result edits, Solar API, model execution/install, download, commit or push.
- HEAD and origin/main: 59cabe0faa932242ceda647ea5ae993bf8af7fc7; both match the requested checkpoint.
- SHA-256: Markdown 2c83555937c09af973fcb4306ce384df19628f7a28fc0695a5273b17c3bdb4cb; DOCX d9c482a796248b9c3cfb1973eb61b430af2c190e3ec1b1017fda9daa09261819; PDF 1163eb61644a3bdd74067a290b435b1a3c6b09cd5889ea38f29dc164521b9bdb.
- Existing uncommitted checker edits and untracked investigation scripts were left untouched.

## Overall decision

**PDF format passes, but the report is not fully ready under reproducibility requirements.** All 106 numeric-check failures were reviewed against context and source files. No actual chemical numeric error was confirmed in this review: 94 context-parser false positives, 7 source-search/notation/unit-conversion findings, and 5 identifier/procedure tokens flagged for missing inline evidence aliases. The stored audit remains failed (303 claims; 197 verified; 106 failed); this manual review does not force a pass.

The ASKCOS/Parrot WSL commands on PDF page 9 put PowerShell continuation character ^ inside a bash -lc payload and retain <user>, <parrot-env>, and <reviewed-reaction.txt> placeholders. They are not copy-runnable. DOCX/PDF conversion also required temporary Markdown normalization after parsing errors in the canonical Markdown table. Direct canonical reproduction was not verified.

**Solar Pro 4 report regeneration is needed for a reproducible submission version**, to repair execution instructions and table/conversion compatibility, not to rerun chemistry. No API call or report edit was made; existing outputs remain preserved.

## 1. Complete review of the 106 numeric failures

Source audit: logs/final_report_numeric_audit.json. F001-F106 retain the JSON failed-claim order; repeated numeric tokens in a line are listed separately. Row-level paths and checker reasons appear below. Meaning/unit decisions by report line follow the table.

| ID | MD line | Token | Checker reason | Classification | Evidence paths |
|---|---:|---:|---|---|---|
| F001 | 6 | 267.369 | unit_or_dimension_mismatch | context-parser false positive; manually checked | results/metoprolol/input.json |
| F002 | 33 | 267.369 | unit_or_dimension_mismatch | context-parser false positive; manually checked | results/metoprolol/input.json |
| F003 | 42 | 1 | molecule_context_mismatch | context-parser false positive; manually checked | results/metoprolol/input.json; skill/synthesis-report/inputs/chemical_identity_registry.json |
| F004 | 43 | 2 | molecule_context_mismatch | context-parser false positive; manually checked | results/metoprolol/input.json; skill/synthesis-report/inputs/chemical_identity_registry.json |
| F005 | 46 | 3 | reaction_stage_mismatch, unit_or_dimension_mismatch | context-parser false positive; manually checked | results/metoprolol/input.json; skill/synthesis-report/inputs/chemical_identity_registry.json |
| F006 | 55 | 11 | reaction_stage_mismatch, unit_or_dimension_mismatch | context-parser false positive; manually checked | results/metoprolol/model_versions.json; results/candidate_screening/metoprolol/aizynthfinder.json; aizynthfinder_status.json |
| F007 | 55 | 4 | measure_semantics_mismatch, reaction_stage_mismatch, unit_or_dimension_mismatch | context-parser false positive; manually checked | results/metoprolol/model_versions.json; results/candidate_screening/metoprolol/aizynthfinder.json; aizynthfinder_status.json |
| F008 | 55 | 3 | measure_semantics_mismatch, reaction_stage_mismatch, unit_or_dimension_mismatch | context-parser false positive; manually checked | results/metoprolol/model_versions.json; results/candidate_screening/metoprolol/aizynthfinder.json; aizynthfinder_status.json |
| F009 | 63 | 3 | molecule_context_mismatch, reaction_stage_mismatch, unit_or_dimension_mismatch | context-parser false positive; manually checked | results/candidate_screening/metoprolol/aizynthfinder.json; aizynthfinder_status.json |
| F010 | 63 | 3 | molecule_context_mismatch, reaction_stage_mismatch, unit_or_dimension_mismatch | context-parser false positive; manually checked | results/candidate_screening/metoprolol/aizynthfinder.json; aizynthfinder_status.json |
| F011 | 69 | 0.98655 | unit_or_dimension_mismatch | context-parser false positive; manually checked | results/candidate_screening/metoprolol/aizynthfinder.json; aizynthfinder_status.json |
| F012 | 73 | 0.0 | unit_or_dimension_mismatch | context-parser false positive; manually checked | results/candidate_screening/metoprolol/aizynthfinder.json; aizynthfinder_status.json |
| F013 | 75 | 0.98655 | unit_or_dimension_mismatch | context-parser false positive; manually checked | results/candidate_screening/metoprolol/aizynthfinder.json; aizynthfinder_status.json |
| F014 | 87 | 2 | measure_semantics_mismatch, molecule_context_mismatch, reaction_stage_mismatch, unit_or_dimension_mismatch | context-parser false positive; manually checked | skill/synthesis-report/inputs/reaction_stage_crosswalk.json; results/candidate_screening/metoprolol/aizynthfinder.json; aizynthfinder_status.json |
| F015 | 97 | 2 | measure_semantics_mismatch, reaction_stage_mismatch | context-parser false positive; manually checked | results/metoprolol/model_versions.json; results/model_smoke_tests/askcos/metoprolol_step2_response_20261215_145218_14390.json; step3_response_20261215_145306_14911.json; status JSON |
| F016 | 97 | 200 | value_not_found_in_cited_sources | search/format limitation; manually traced | results/metoprolol/model_versions.json; results/model_smoke_tests/askcos/metoprolol_step2_response_20261215_145218_14390.json; step3_response_20261215_145306_14911.json; status JSON |
| F017 | 97 | 10 | measure_semantics_mismatch, reaction_stage_mismatch | context-parser false positive; manually checked | results/metoprolol/model_versions.json; results/model_smoke_tests/askcos/metoprolol_step2_response_20261215_145218_14390.json; step3_response_20261215_145306_14911.json; status JSON |
| F018 | 101 | 4 | molecule_context_mismatch, reaction_stage_mismatch | context-parser false positive; manually checked | results/model_smoke_tests/askcos/metoprolol_step2_response_20261215_145218_14390.json; step3_response_20261215_145306_14911.json; status JSON; US6252113B1 https://patents.google.com/patent/US6252113B1/en; report/metoprolol_model_patent_comparison_2026-12-16.md |
| F019 | 108 | 4 | molecule_context_mismatch | context-parser false positive; manually checked | results/model_smoke_tests/askcos/metoprolol_step2_response_20261215_145218_14390.json; step3_response_20261215_145306_14911.json; status JSON |
| F020 | 112 | 0.05562 | unit_or_dimension_mismatch | context-parser false positive; manually checked | results/model_smoke_tests/askcos/metoprolol_step2_response_20261215_145218_14390.json; step3_response_20261215_145306_14911.json; status JSON |
| F021 | 124 | 0.27417 | unit_or_dimension_mismatch | context-parser false positive; manually checked | results/model_smoke_tests/askcos/metoprolol_step2_response_20261215_145218_14390.json; step3_response_20261215_145306_14911.json; status JSON |
| F022 | 130 | 24.04 | measure_semantics_mismatch, reaction_stage_mismatch, unit_or_dimension_mismatch | context-parser false positive; manually checked | results/metoprolol/model_versions.json; results/candidate_screening/parrot_candidate_conditions_2026-12-15.csv; skill/synthesis-report/inputs/reaction_stage_crosswalk.json |
| F023 | 130 | 15 | reaction_stage_mismatch, unit_or_dimension_mismatch | context-parser false positive; manually checked | results/metoprolol/model_versions.json; results/candidate_screening/parrot_candidate_conditions_2026-12-15.csv; skill/synthesis-report/inputs/reaction_stage_crosswalk.json |
| F024 | 130 | 0 | measure_semantics_mismatch, reaction_stage_mismatch, unit_or_dimension_mismatch | context-parser false positive; manually checked | results/metoprolol/model_versions.json; results/candidate_screening/parrot_candidate_conditions_2026-12-15.csv; skill/synthesis-report/inputs/reaction_stage_crosswalk.json |
| F025 | 138 | −1.224 | unit_or_dimension_mismatch | context-parser false positive; manually checked | results/candidate_screening/parrot_candidate_conditions_2026-12-15.csv |
| F026 | 146 | −1.2225 | unit_or_dimension_mismatch | context-parser false positive; manually checked | results/candidate_screening/parrot_candidate_conditions_2026-12-15.csv |
| F027 | 152 | −1.224 | reaction_stage_mismatch, unit_or_dimension_mismatch | context-parser false positive; manually checked | results/model_smoke_tests/askcos/metoprolol_step2_response_20261215_145218_14390.json; step3_response_20261215_145306_14911.json; status JSON; results/candidate_screening/parrot_candidate_conditions_2026-12-15.csv; US6252113B1 https://patents.google.com/patent/US6252113B1/en; report/metoprolol_model_patent_comparison_2026-12-16.md |
| F028 | 152 | 4 | molecule_context_mismatch, reaction_stage_mismatch, unit_or_dimension_mismatch | context-parser false positive; manually checked | results/model_smoke_tests/askcos/metoprolol_step2_response_20261215_145218_14390.json; step3_response_20261215_145306_14911.json; status JSON; results/candidate_screening/parrot_candidate_conditions_2026-12-15.csv; US6252113B1 https://patents.google.com/patent/US6252113B1/en; report/metoprolol_model_patent_comparison_2026-12-16.md |
| F029 | 152 | 50 | reaction_stage_mismatch | context-parser false positive; manually checked | results/model_smoke_tests/askcos/metoprolol_step2_response_20261215_145218_14390.json; step3_response_20261215_145306_14911.json; status JSON; results/candidate_screening/parrot_candidate_conditions_2026-12-15.csv; US6252113B1 https://patents.google.com/patent/US6252113B1/en; report/metoprolol_model_patent_comparison_2026-12-16.md |
| F030 | 152 | 50 | reaction_stage_mismatch | context-parser false positive; manually checked | results/model_smoke_tests/askcos/metoprolol_step2_response_20261215_145218_14390.json; step3_response_20261215_145306_14911.json; status JSON; results/candidate_screening/parrot_candidate_conditions_2026-12-15.csv; US6252113B1 https://patents.google.com/patent/US6252113B1/en; report/metoprolol_model_patent_comparison_2026-12-16.md |
| F031 | 152 | 60 | reaction_stage_mismatch | context-parser false positive; manually checked | results/model_smoke_tests/askcos/metoprolol_step2_response_20261215_145218_14390.json; step3_response_20261215_145306_14911.json; status JSON; results/candidate_screening/parrot_candidate_conditions_2026-12-15.csv; US6252113B1 https://patents.google.com/patent/US6252113B1/en; report/metoprolol_model_patent_comparison_2026-12-16.md |
| F032 | 152 | 80 | reaction_stage_mismatch | context-parser false positive; manually checked | results/model_smoke_tests/askcos/metoprolol_step2_response_20261215_145218_14390.json; step3_response_20261215_145306_14911.json; status JSON; results/candidate_screening/parrot_candidate_conditions_2026-12-15.csv; US6252113B1 https://patents.google.com/patent/US6252113B1/en; report/metoprolol_model_patent_comparison_2026-12-16.md |
| F033 | 152 | 98 | molecule_context_mismatch, reaction_stage_mismatch | context-parser false positive; manually checked | results/model_smoke_tests/askcos/metoprolol_step2_response_20261215_145218_14390.json; step3_response_20261215_145306_14911.json; status JSON; results/candidate_screening/parrot_candidate_conditions_2026-12-15.csv; US6252113B1 https://patents.google.com/patent/US6252113B1/en; report/metoprolol_model_patent_comparison_2026-12-16.md |
| F034 | 153 | −1.2225 | reaction_stage_mismatch, unit_or_dimension_mismatch | context-parser false positive; manually checked | results/model_smoke_tests/askcos/metoprolol_step2_response_20261215_145218_14390.json; step3_response_20261215_145306_14911.json; status JSON; results/candidate_screening/parrot_candidate_conditions_2026-12-15.csv; US6252113B1 https://patents.google.com/patent/US6252113B1/en; report/metoprolol_model_patent_comparison_2026-12-16.md |
| F035 | 165 | 1,188 | molecule_context_mismatch | context-parser false positive; manually checked | results/yieldbert_reference_dataset/heldout_metrics.json |
| F036 | 177 | 2048 | molecule_context_mismatch, unit_or_dimension_mismatch | context-parser false positive; manually checked | results/metoprolol/model_versions.json; results/drfp_reference_dataset/heldout_metrics.json |
| F037 | 177 | 3 | measure_semantics_mismatch, molecule_context_mismatch, unit_or_dimension_mismatch | context-parser false positive; manually checked | results/metoprolol/model_versions.json; results/drfp_reference_dataset/heldout_metrics.json |
| F038 | 177 | 577 | molecule_context_mismatch, unit_or_dimension_mismatch | context-parser false positive; manually checked | results/metoprolol/model_versions.json; results/drfp_reference_dataset/heldout_metrics.json |
| F039 | 177 | 225 | molecule_context_mismatch, unit_or_dimension_mismatch | context-parser false positive; manually checked | results/metoprolol/model_versions.json; results/drfp_reference_dataset/heldout_metrics.json |
| F040 | 193 | 0.98655 | unit_or_dimension_mismatch | context-parser false positive; manually checked | results/candidate_screening/metoprolol/aizynthfinder.json; aizynthfinder_status.json |
| F041 | 194 | 0.05562 | unit_or_dimension_mismatch | context-parser false positive; manually checked | results/model_smoke_tests/askcos/metoprolol_step2_response_20261215_145218_14390.json; step3_response_20261215_145306_14911.json; status JSON |
| F042 | 194 | 0.27417 | unit_or_dimension_mismatch | context-parser false positive; manually checked | results/model_smoke_tests/askcos/metoprolol_step2_response_20261215_145218_14390.json; step3_response_20261215_145306_14911.json; status JSON |
| F043 | 195 | −1.224 | unit_or_dimension_mismatch | context-parser false positive; manually checked | results/candidate_screening/parrot_candidate_conditions_2026-12-15.csv |
| F044 | 195 | −1.2225 | unit_or_dimension_mismatch | context-parser false positive; manually checked | results/candidate_screening/parrot_candidate_conditions_2026-12-15.csv |
| F045 | 207 | 4 | molecule_context_mismatch | context-parser false positive; manually checked | US6252113B1 https://patents.google.com/patent/US6252113B1/en; report/metoprolol_model_patent_comparison_2026-12-16.md |
| F046 | 224 | 2 | measure_semantics_mismatch | context-parser false positive; manually checked | results/metoprolol/model_versions.json |
| F047 | 230 | 3.1 | molecule_context_mismatch, unit_or_dimension_mismatch | context-parser false positive; manually checked | results/metoprolol/model_versions.json; logs/synthex_demo_2026-12-15.md |
| F048 | 236 | 2.0 | unit_or_dimension_mismatch | context-parser false positive; manually checked | results/mopac_metoprolol/summary.json |
| F049 | 236 | 5 | unit_or_dimension_mismatch | context-parser false positive; manually checked | results/mopac_metoprolol/summary.json |
| F050 | 236 | 0.1 | unit_or_dimension_mismatch | context-parser false positive; manually checked | results/mopac_metoprolol/summary.json |
| F051 | 243 | 4 | molecule_context_mismatch | context-parser false positive; manually checked | results/mopac_metoprolol/summary.json |
| F052 | 243 | 2 | molecule_context_mismatch | context-parser false positive; manually checked | results/mopac_metoprolol/summary.json |
| F053 | 243 | 23 | molecule_context_mismatch | context-parser false positive; manually checked | results/mopac_metoprolol/summary.json |
| F054 | 243 | −71.04949 | molecule_context_mismatch | context-parser false positive; manually checked | results/mopac_metoprolol/summary.json |
| F055 | 243 | −9.019 | molecule_context_mismatch | context-parser false positive; manually checked | results/mopac_metoprolol/summary.json |
| F056 | 243 | 0.008 | molecule_context_mismatch | context-parser false positive; manually checked | results/mopac_metoprolol/summary.json |
| F057 | 243 | 0.348 | molecule_context_mismatch | context-parser false positive; manually checked | results/mopac_metoprolol/summary.json |
| F058 | 243 | 0.09726 | molecule_context_mismatch | context-parser false positive; manually checked | results/mopac_metoprolol/summary.json |
| F059 | 244 | 10 | molecule_context_mismatch | context-parser false positive; manually checked | results/mopac_metoprolol/summary.json |
| F060 | 244 | −25.12150 | molecule_context_mismatch | context-parser false positive; manually checked | results/mopac_metoprolol/summary.json |
| F061 | 244 | −10.784 | molecule_context_mismatch | context-parser false positive; manually checked | results/mopac_metoprolol/summary.json |
| F062 | 244 | 0.506 | molecule_context_mismatch | context-parser false positive; manually checked | results/mopac_metoprolol/summary.json |
| F063 | 244 | 3.211 | molecule_context_mismatch | context-parser false positive; manually checked | results/mopac_metoprolol/summary.json |
| F064 | 244 | 0.06998 | molecule_context_mismatch | context-parser false positive; manually checked | results/mopac_metoprolol/summary.json |
| F065 | 245 | 13 | molecule_context_mismatch | context-parser false positive; manually checked | results/mopac_metoprolol/summary.json |
| F066 | 245 | −15.25455 | molecule_context_mismatch | context-parser false positive; manually checked | results/mopac_metoprolol/summary.json |
| F067 | 245 | −9.290 | molecule_context_mismatch | context-parser false positive; manually checked | results/mopac_metoprolol/summary.json |
| F068 | 245 | 3.591 | molecule_context_mismatch | context-parser false positive; manually checked | results/mopac_metoprolol/summary.json |
| F069 | 245 | 1.681 | molecule_context_mismatch | context-parser false positive; manually checked | results/mopac_metoprolol/summary.json |
| F070 | 245 | 0.07571 | molecule_context_mismatch | context-parser false positive; manually checked | results/mopac_metoprolol/summary.json |
| F071 | 254 | 7 | unit_or_dimension_mismatch | context-parser false positive; manually checked | results/epi_suite_metoprolol/raw_response.json; metadata.json; results/epi_suite_route_materials/comparison.csv; report/additional_analyses_and_harness_review_2026-12-16.md; results/epi_suite_route_materials/analysis.md |
| F072 | 254 | 200 | unit_or_dimension_mismatch | context-parser false positive; manually checked | results/epi_suite_metoprolol/raw_response.json; metadata.json; results/epi_suite_route_materials/comparison.csv; report/additional_analyses_and_harness_review_2026-12-16.md; results/epi_suite_route_materials/analysis.md |
| F073 | 254 | 7 | unit_or_dimension_mismatch | context-parser false positive; manually checked | results/epi_suite_metoprolol/raw_response.json; metadata.json; results/epi_suite_route_materials/comparison.csv; report/additional_analyses_and_harness_review_2026-12-16.md; results/epi_suite_route_materials/analysis.md |
| F074 | 262 | 2 | unit_or_dimension_mismatch | context-parser false positive; manually checked | results/epi_suite_metoprolol/raw_response.json; metadata.json; results/epi_suite_route_materials/comparison.csv |
| F075 | 262 | 10 | value_not_found_in_cited_sources | search/format limitation; manually traced | results/epi_suite_metoprolol/raw_response.json; metadata.json; results/epi_suite_route_materials/comparison.csv |
| F076 | 271 | 116.05 | value_not_found_in_cited_sources | search/format limitation; manually traced | results/epi_suite_metoprolol/raw_response.json; metadata.json; results/epi_suite_route_materials/comparison.csv; report/additional_analyses_and_harness_review_2026-12-16.md; results/epi_suite_route_materials/analysis.md |
| F077 | 271 | 116.85 | value_not_found_in_cited_sources | search/format limitation; manually traced | results/epi_suite_metoprolol/raw_response.json; metadata.json; results/epi_suite_route_materials/comparison.csv; report/additional_analyses_and_harness_review_2026-12-16.md; results/epi_suite_route_materials/analysis.md |
| F078 | 323 | 4 | molecule_context_mismatch, reaction_stage_mismatch | context-parser false positive; manually checked | results/metoprolol/reactive_site_accessibility/analysis.json; site_sasa.csv |
| F079 | 323 | 2 | molecule_context_mismatch, reaction_stage_mismatch | context-parser false positive; manually checked | results/metoprolol/reactive_site_accessibility/analysis.json; site_sasa.csv |
| F080 | 323 | 8 | molecule_context_mismatch, reaction_stage_mismatch | context-parser false positive; manually checked | results/metoprolol/reactive_site_accessibility/analysis.json; site_sasa.csv |
| F081 | 323 | 33.273 | molecule_context_mismatch, reaction_stage_mismatch | context-parser false positive; manually checked | results/metoprolol/reactive_site_accessibility/analysis.json; site_sasa.csv |
| F082 | 323 | 362.902 | molecule_context_mismatch, reaction_stage_mismatch | context-parser false positive; manually checked | results/metoprolol/reactive_site_accessibility/analysis.json; site_sasa.csv |
| F083 | 324 | 1 | molecule_context_mismatch, reaction_stage_mismatch | context-parser false positive; manually checked | results/metoprolol/reactive_site_accessibility/analysis.json; site_sasa.csv |
| F084 | 324 | 2.057 | molecule_context_mismatch, reaction_stage_mismatch | context-parser false positive; manually checked | results/metoprolol/reactive_site_accessibility/analysis.json; site_sasa.csv |
| F085 | 324 | 240.363 | molecule_context_mismatch, reaction_stage_mismatch | context-parser false positive; manually checked | results/metoprolol/reactive_site_accessibility/analysis.json; site_sasa.csv |
| F086 | 325 | 11 | molecule_context_mismatch, reaction_stage_mismatch | context-parser false positive; manually checked | results/metoprolol/reactive_site_accessibility/analysis.json; site_sasa.csv |
| F087 | 325 | 13.002 | molecule_context_mismatch, reaction_stage_mismatch | context-parser false positive; manually checked | results/metoprolol/reactive_site_accessibility/analysis.json; site_sasa.csv |
| F088 | 325 | 450.899 | molecule_context_mismatch, reaction_stage_mismatch | context-parser false positive; manually checked | results/metoprolol/reactive_site_accessibility/analysis.json; site_sasa.csv |
| F089 | 326 | 3 | molecule_context_mismatch, reaction_stage_mismatch | context-parser false positive; manually checked | results/metoprolol/reactive_site_accessibility/analysis.json; site_sasa.csv |
| F090 | 326 | 14.185 | molecule_context_mismatch, reaction_stage_mismatch | context-parser false positive; manually checked | results/metoprolol/reactive_site_accessibility/analysis.json; site_sasa.csv |
| F091 | 326 | 233.287 | molecule_context_mismatch, reaction_stage_mismatch | context-parser false positive; manually checked | results/metoprolol/reactive_site_accessibility/analysis.json; site_sasa.csv |
| F092 | 374 | 0.98655 | unit_or_dimension_mismatch | context-parser false positive; manually checked | results/candidate_screening/metoprolol/aizynthfinder.json; aizynthfinder_status.json |
| F093 | 377 | 0 | value_not_found_in_cited_sources | search/format limitation; manually traced | results/candidate_screening/parrot_candidate_conditions_2026-12-15.csv |
| F094 | 408 | 2 | missing_evidence_citation | metadata/procedure token; citation-rule finding | skill/synthesis-report/scripts/prepare_target.py; results/metoprolol/figures/structure.png |
| F095 | 438 | 2 | missing_evidence_citation | metadata/procedure token; citation-rule finding | skill/synthesis-report/scripts/run_askcos_cpu_smoke.sh; results/model_smoke_tests/askcos/ |
| F096 | 451 | 2 | missing_evidence_citation | metadata/procedure token; citation-rule finding | skill/synthesis-report/scripts/run_parrot_cpu.py; results/candidate_screening/parrot_candidate_conditions_2026-12-15.csv |
| F097 | 487 | 4 | missing_evidence_citation | metadata/procedure token; citation-rule finding | results/metoprolol/model_versions.json; logs/final_report_quality_audit_2026-12-16.md |
| F098 | 502 | 20 | value_not_found_in_cited_sources | search/format limitation; manually traced | results/metoprolol/model_versions.json |
| F099 | 502 | 20 | value_not_found_in_cited_sources | search/format limitation; manually traced | results/metoprolol/model_versions.json |
| F100 | 508 | 267.369 | unit_or_dimension_mismatch | context-parser false positive; manually checked | results/metoprolol/input.json; results/metoprolol/model_versions.json; US6252113B1 https://patents.google.com/patent/US6252113B1/en; report/metoprolol_model_patent_comparison_2026-12-16.md |
| F101 | 510 | 3 | measure_semantics_mismatch, molecule_context_mismatch, reaction_stage_mismatch, unit_or_dimension_mismatch | context-parser false positive; manually checked | results/candidate_screening/metoprolol/aizynthfinder.json; aizynthfinder_status.json; skill/synthesis-report/inputs/reaction_stage_crosswalk.json; skill/synthesis-report/inputs/chemical_identity_registry.json |
| F102 | 510 | 4 | measure_semantics_mismatch, molecule_context_mismatch, reaction_stage_mismatch, unit_or_dimension_mismatch | context-parser false positive; manually checked | results/candidate_screening/metoprolol/aizynthfinder.json; aizynthfinder_status.json; skill/synthesis-report/inputs/reaction_stage_crosswalk.json; skill/synthesis-report/inputs/chemical_identity_registry.json |
| F103 | 510 | 0.98655 | molecule_context_mismatch, reaction_stage_mismatch, unit_or_dimension_mismatch | context-parser false positive; manually checked | results/candidate_screening/metoprolol/aizynthfinder.json; aizynthfinder_status.json; skill/synthesis-report/inputs/reaction_stage_crosswalk.json; skill/synthesis-report/inputs/chemical_identity_registry.json |
| F104 | 510 | 3 | measure_semantics_mismatch, molecule_context_mismatch, reaction_stage_mismatch, unit_or_dimension_mismatch | context-parser false positive; manually checked | results/candidate_screening/metoprolol/aizynthfinder.json; aizynthfinder_status.json; skill/synthesis-report/inputs/reaction_stage_crosswalk.json; skill/synthesis-report/inputs/chemical_identity_registry.json |
| F105 | 520 | 6 | molecule_context_mismatch, unit_or_dimension_mismatch | context-parser false positive; manually checked | results/metoprolol/model_versions.json; report/additional_analyses_and_harness_review_2026-12-16.md; results/epi_suite_route_materials/analysis.md |
| F106 | 554 | 3 | missing_evidence_citation | metadata/procedure token; citation-rule finding | results/metoprolol/figures/metoprolol_mopac_pm7_3d.png |

### Context and meaning checks by report line
- MD line 6: 267.369 g/mol is average molar mass and matches input/RDKit; exact mass differs.
- MD line 33: Repeated average molecular weight matches input.json.
- MD line 42: 1 is a table row identifier; identity registry confirms name/SMILES.
- MD line 43: 2 is a table row identifier; epichlorohydrin identity matches registry.
- MD line 46: R3/name numbering; 3-chloroperoxybenzoic acid pair matches registry.
- MD line 55: Python/model versions, three reactions and four stock precursors match model_versions/raw route.
- MD line 63: R3 exists in raw model output but is labeled unverified, not patent validated.
- MD line 69: 0.98655 is raw AiZynth state score, explicitly not yield/probability.
- MD line 73: 0.0 is Unrecognized classification score, not yield.
- MD line 75: Repeated raw state score, distinguished from yield.
- MD line 87: Two patent steps and R2-to-F1/R1-to-F2 match crosswalk.
- MD line 97: Two requests, HTTP 200, ten recommendations match ASKCOS records.
- MD line 101: F1 and patent Step 1 match working example.
- MD line 108: 1.0 is ASKCOS phenol base amount; source unit is explicitly unknown.
- MD line 112: 0.05562 is ASKCOS F1 rank score, not yield.
- MD line 124: 0.27417 is ASKCOS F2 rank score, not yield.
- MD line 130: 24.04 OS version; 15 Parrot top-k; 0 is negated in prose. CSV/config show no temperature prediction.
- MD line 138: -1.224 matches Parrot F1 top score.
- MD line 146: -1.2225 matches Parrot F2 top score.
- MD line 152: Mixed table: ASKCOS raw output, Parrot score, patent conditions/yield are distinct columns and sources.
- MD line 153: F2 identifier and Parrot rank match source records.
- MD line 165: 1,188 matches Yield-BERT held-out rows; separate benchmark.
- MD line 177: 2048/radius 3 and 577+225 match DRFP benchmark.
- MD line 193: Repeated AiZynth score, not yield.
- MD line 194: ASKCOS F1/F2 scores match raw responses.
- MD line 195: Parrot F1/F2 scores match CSV.
- MD line 207: Patent equivalents, temperatures, times, yields and purity checked against US6252113B1.
- MD line 224: Two Parrot result sets refer to F1/F2.
- MD line 230: Gemini 3.1 is configured model identifier; target inference not run.
- MD line 236: MOPAC version, PM7, species count and GNORM are summary metadata.
- MD line 243: Phenol row atom count and descriptors match summary.
- MD line 244: Epichlorohydrin row values match summary.
- MD line 245: Isopropylamine row values match summary.
- MD line 254: HTTP 200 and seven route materials match EPI files; target separate, route experimentalValues empty.
- MD line 262: 10 is scientific exponent; vapor pressure matches raw EPI response.
- MD line 271: 389.2-390 K converts to 116.05-116.85 C; original range/source in supporting analysis.
- MD line 323: Phenol table index/stage/atom index and SASA match analysis.json.
- MD line 324: Epichlorohydrin index/SASA match analysis.json.
- MD line 325: Intermediate index/SASA match analysis.json.
- MD line 326: Isopropylamine index/SASA match analysis.json.
- MD line 374: Repeated AiZynth score, not yield/probability.
- MD line 377: Zero is negated in prose; CSV/config show no temperature prediction.
- MD line 408: 2D is image type; script and structure.png support output.
- MD line 438: Two ASKCOS outputs reused; both responses exist.
- MD line 451: Two Parrot F1/F2 outputs; CSV confirms.
- MD line 487: Solar Pro 4 is a model identifier, not a measurement.
- MD line 502: 20-page and two-repair limits are policy; checker searched wrong alias.
- MD line 508: 267.369 is average MW; exact monoisotopic mass is about 267.183 Da.
- MD line 510: 3 reactions/four stock precursors/score match raw route; R3 labeled unverified.
- MD line 520: Six is model count, not measured property.
- MD line 554: 3D is a figure-type label; cited image exists.

### Key cross-checks

- Metoprolol SMILES COCCc1ccc(OCC(O)CNC(C)C)cc1 parsed in RDKit 2023.09.6 and matched its canonical SMILES. Formula C15H25NO3; average molecular weight 267.369 g/mol. Exact monoisotopic mass about 267.183 Da is a different measure.
- AiZynthFinder top tree: 3 reactions, four terminal stock precursors, state score about 0.98655. R3 is raw model output but labeled an unverified hypothesis; patent-backed forward route is F1/F2.
- ASKCOS two responses support HTTP results, ten recommendations each, raw agents/temperature/scores. Parrot CSV supports F1/F2 top scores and 15 ranks each; it has no temperature column. Scores are not yields.
- US6252113B1 working example supports F1 about 80% theoretical yield/98% GC purity and F2 about 95% theoretical yield/96% purity. [Patent](https://patents.google.com/patent/US6252113B1/en).
- Yield-BERT 1,188 held-out rows and DRFP 2048/radius-3, 577+225 split match separate benchmark records, not Metoprolol inference.
- MOPAC summary, EPI raw/batch files, NIST 389.2-390 K conversion to 116.05-116.85 C in supporting analysis, and SASA analysis.json were checked.
- Five citation findings concern identifiers/procedure numbers, not chemical measurements; missing inline alias remains a traceability finding.

### Checker provenance limitation

Working-tree check_numbers.py blob cc77467a6ecd4c68174a89f7a59240961c9e6863 differs from origin/main blob 827ce12f535bc143d8ebd39f049ac074ff016f5e; the local file is modified/uncommitted. The saved audit cannot be claimed as generated with the remote committed checker. No checker edit or rerun was made; failed status is retained.

## 2. Scientific validity

- Metoprolol name, SMILES connectivity, formula and average molecular weight match input/RDKit; stereochemistry is unspecified as stated.
- Reactant/intermediate identity table matches the registry. O=C(OO)c1cccc(Cl)c1 is 3-chloroperoxybenzoic acid. The earlier chloroacetic-acid-peroxide misnaming is absent from latest Markdown.
- Retrosynthesis R1/R2/R3 and patent forward steps F1/F2 are distinct. R3 is not presented as experimentally verified.
- AiZynth/ASKCOS/Parrot ranking scores, patent yields, Yield-BERT/DRFP scope, and SynthEx offline demo versus live not-run are distinguished.
- MOPAC is isolated gas-phase descriptors; EPI estimates include outliers; Discovery Studio is visualization; RDKit/FreeSASA is a static single-conformer SASA proxy. No quantitative barrier/accessibility claim was found.

## 3. PDF, figures, rubric and professor example

Package validator result: passed=true; DOCX valid; PDF 10 pages; 4 images; 22 tables; 191 paragraphs; errors 0. PDF text is present on all 10 pages, no replacement characters, A4-like dimensions. Page image counts: 1,1,0,0,0,0,2,0,0,0. Four Markdown image paths exist (structure, two-step route, DS ball-and-stick, DS CPK); no obvious clipping was observed. Some tables/index text are small and need zoom.

The page 9 shell commands have real syntax/placeholder problems. Code-fence wrapping is poor. Report line 236 has a spacing typo in its Korean phrase for coordinates. Line 368 installation chronology is not false but reads like an interim status note.

Direct Markdown conversion hit a table-column parsing error. DOCX/PDF were produced from ignored .cache/final_report_conversion/metoprolol_final_render.md after temporary cell/image-path normalization. Thus output reflects current text, but was not generated from canonical Markdown in a clean reproducible pipeline.

Professor example README and 31-file inventory are in logs/professor_reference_audit_2026-12-16.json. The original ZIP is absent locally; extracted copy exists.

| Rubric | Status | Evidence and limits |
|---|---|---|
| Synthesis diversity (30) | Partial | Actual AiZynth route, ASKCOS/Parrot conditions, patent conditions/yields; SynthEx live not run, target yield models inapplicable. |
| Readability/chemical visuals (30) | Partial | 10 pages, 4 images, 22 tables, structure/route/DS figures; page 9 commands invalid and code dense. |
| Skill reproducibility (20) | Partial; required repair | Skill/runners/raw results/manifests present; WSL error, temporary normalization, failed numeric audit, no clean-clone full-pipeline proof. |
| Additional analysis (20) | Partial | MOPAC, EPI, DS visualization, RDKit/FreeSASA, reasoning comparison; Pi/Feynman model calls and live SynthEx not run. |
| Six official URLs/version/status | Documented | Repository URLs/commits/status present; not all six ran target inference. |
| Prediction vs patent yield | Satisfied | Ranking scores separated from experimental yields. |
| Maximum 20 pages | Format satisfied | Actual PDF is 10 pages; validator passed. |
| Example submission structure | Core items present | README, Skill, scripts, raw/derived results, figures, MD/DOCX/PDF. Original ZIP is not in submission. |

## 4. Remote and Skill reproducibility

- HEAD and origin/main: 59cabe0faa932242ceda647ea5ae993bf8af7fc7. PDF local/remote blob match: True. Markdown match: True. Latest 10-page PDF is on main.
- Remote tree includes canonical Skill, evidence manifest, runners, model_versions, raw AiZynth/ASKCOS/Parrot results, benchmarks, MOPAC/EPI/DS/SASA evidence and final files.
- Skill uses manifest default Metoprolol for the short prompt and directs active OpenCode Solar Pro 4 max session to read evidence, author Markdown and run finalizer. This audit did not call Solar or rerun the prompt.
- Content audit record is passed; numeric audit remains failed. External weights/databases/Docker images are outside Git, so full clean-clone inference cannot be claimed.

## 5. Issue priority

### Required
1. Fix WSL commands: remove ^ inside Bash payload, use valid &&/newline and real path or explicit substitutions; make examples copy-runnable.
2. Correct canonical Markdown tables so conversion needs no temporary overflow-cell normalization.
3. Run content/numeric checks and conversion/page validation on canonical Markdown; never suppress checker failures.

### Optional
- Add direct NIST/Canada/TCI links beside EPI table values; supporting analysis has source/calc.
- Improve dense index/code wrapping and lines 236/368.
- Reconcile local vs remote checker provenance during future authorized work.

### No correction indicated by this audit
Metoprolol identity, mCPBA identity, R/F mapping, unverified R3, ranking-score/yield distinction, target yield-model applicability, SynthEx status, MOPAC/EPI/DS/SASA limits, PDF page count and file integrity showed no error in reviewed evidence.

## 6. HACL update suggestions

HACL files were not modified. Later add to logs/HACL_AI_verification_evidence.md and draft:
- 2026-12-17 read-only review: all 106 numeric findings classified; no actual chemical numeric error found; automated checker remains failed.
- RDKit average MW versus exact mass distinction.
- Invalid WSL commands and temporary conversion normalization; Solar regeneration recommendation.
- Package validation 10 pages/4 images/22 tables passed; canonical conversion not verified.
- No API call, report edit, experiment, commit or push in this audit.

## 7. Final status

**NOT FULLY READY.** PDF format/page limit pass and this review found no substantive numeric error among the 106 checker findings. Checker remains failed; WSL instructions are invalid; canonical Markdown conversion was not demonstrated. Solar Pro 4 should repair the instructions/table and regenerate DOCX/PDF from the same canonical Markdown. This audit preserved existing outputs and did not call API, edit report, commit or push.
