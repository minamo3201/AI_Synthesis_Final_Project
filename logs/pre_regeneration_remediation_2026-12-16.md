# Final report pre-regeneration remediation

Date: 2026-12-16 (Asia/Seoul)

## Scope

- No Solar API call, model installation, model execution, or report prose editing was performed.
- Existing Solar-authored Markdown/DOCX/PDF were copied byte-for-byte to `report/archive/preaudit_2026-12-16/`; SHA-256 and byte lengths match `archive_manifest.json`.
- Only Skill guidance, project-owned validation scripts, evidence manifests, and audit/HACL documentation were changed.

## Findings fixed in Skill/code

1. Added a project identity registry and required name/SMILES pairing in a table row; the checker also blocks known incorrect aliases.
2. Added a reaction-stage crosswalk: AiZynth R1→patent F2, R2→F1, R3 has no patent step; condition Step 2→F1 and Step 3→F2. The proposed allyl-chloride-to-epichlorohydrin branch must be labeled an unverified model hypothesis.
3. Added a report requirement for all six official repository URLs, branches, full commit SHAs, and known package/model versions or an explicit unavailable-version note.
4. Added checks against stale report/PDF and OpenCode status statements and malformed/overlong chained command blocks.
5. Reworked numeric auditing to follow the evidence index (17 aliases, 61 relevant files), require claim-level aliases, and compare numeric value plus detectable measure, unit/dimension, molecule, and stage context. Missing or ambiguous evidence is a hard failure.
6. The ordered finalizer refuses missing/empty Markdown, runs content and numeric audits, then DOCX, Edge PDF, and actual package/page validation. It never writes report prose.

## Commands and verification

```powershell
python -m py_compile skill/synthesis-report/scripts/check_numbers.py skill/synthesis-report/scripts/finalize_report.py skill/synthesis-report/scripts/validate_report_content.py skill/synthesis-report/scripts/test_finalize_report_pipeline.py
python skill/synthesis-report/scripts/test_finalize_report_pipeline.py
python skill/synthesis-report/scripts/validate_report_inputs.py --output logs/report_input_audit_2026-12-16_finalpreflight.json
```

- `py_compile`: passed.
- Fixture pipeline: passed 6 checks, including correct claim acceptance, wrong molecule/unit/stage rejection, uncited-value rejection, static content contract, 1-page DOCX/PDF creation and package validation. The current submission Markdown SHA-256 was unchanged across the fixture run.
- Manifest/input preflight: 72 paths checked, 0 missing, 0 errors.
- Existing report content audit: intentionally failed for identity rows, official model sources, route numbering/crosswalk, unverified R3 wording, stale status, and command formatting. The pre-existing authored report was left untouched.
- Existing report numeric audit: intentionally failed because numeric factual claims do not carry the new claim-level evidence aliases. This is an unsupported-claim count, not a count of scientifically disproven values. The earlier manual audit of 183 flags is a separate method and its total is not directly comparable.

## Attempt notes

- First fixture pass exposed that the static content fixture did not include explicit English direction labels; the fixture was corrected to model the contract clearly.
- The first full fixture conversion correctly failed the package validator because its synthetic Markdown omitted the generated image; the fixture was corrected to embed its synthetic image. The rerun passed.
- The existing report's failed preflight is expected and means it needs a new user-generated version; no checker bypass was introduced.

## State for user

The preparation for a short-prompt Solar Pro 4 max regeneration is ready. The current report remains a pre-audit version and is not approved for submission. After regeneration, run `finalize_report.py`; do not submit until every audit passes and the actual PDF is at most 20 pages.


## Current-session execution policy correction (2026-12-16)

The earlier next-step note saying that the user should launch a future Solar run is superseded by the current user instruction. The exact minimal prompt is authorization for the active OpenCode Solar Pro 4 max session to write the report and perform local finalization in that same session. It must not request another approval or a separate Solar call. Validation failures permit up to two evidence-grounded edits to Solar's own draft; never modify evidence, suppress errors, or loop indefinitely. This policy update does not claim that the report has since been generated or validated.
