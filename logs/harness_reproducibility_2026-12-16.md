# Harness reproducibility work log — 2026-12-16

- Read-only status: OpenCode 1.19.6 has an Upstage auth entry; the secret value was not read. Pi 0.73.1 is installed with no configured Solar model/key. Feynman 0.5.85 doctor reports zero authenticated providers/models. No login or API request was performed.
- Feynman official setup and installed package source confirm Pro-class IDs are rejected. Solar Pro 4 is therefore not a supported Feynman test target under current policy; no alias workaround attempted.
- Added Pi custom provider template with `$UPSTAGE_API_KEY` reference and xhigh-to-max mapping. It has not been installed in user config or exercised against the API.
- Clean local clone passed 59-path report-input validation (zero missing/errors; expected final outputs absent) and 13/13 Skill requirement audit.
- RDKit/FreeSASA recomputation in the clone initially failed the existing source SHA-256 guard. Diagnosis: clone's worktree used CRLF due global `core.autocrlf=true`, while manifest hashes identify LF source bytes. Added `.gitattributes` `-text` for MOPAC raw outputs. A hash-comparison command then initially looked in the wrong nested output path and did not compare; no source or result was overwritten. A post-commit fresh-clone rerun is still required.
- One PowerShell pre-commit scan command had a quoting/parser error; it ran no scan and changed no files. Reissued with a simpler literal-safe command; JSON parsing and `git diff --check` passed, and the targeted credential-pattern scan returned no matches.
- PowerShell first displayed Korean Markdown as mojibake; a subsequent Python UTF-8 code-point scan found zero U+FFFD in Skill, progress, plan, and three audit files. This was terminal rendering, not file corruption; no rewrite was needed.
- No Solar API, final report, package install, model inference, external account login, or data-mining project access occurred.
