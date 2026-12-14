# PROGRESS.md

Updated: 2026-12-14 (Asia/Seoul)

## Current state

- Correct root: ``AI_Synthesis_Final_Project``.
- Git branch: `main`; `origin` points at `https://github.com/minamo3201/AI_Synthesis_Final_Project.git`; read-only `git ls-remote --heads origin` returned no branch refs. There is no local commit yet; the initial files are staged from the prior turn.
- Six official source clones are present under `models/`; their commits and shallow/object-integrity checks are in `logs/repository_verification.md`.
- Professor ZIP is extracted under `reference/` and ignored from Git. Its model results are reference-only.
- `skill/synthesis-report/SKILL.md` and four professor-provided post-processing scripts are in the project-owned Skill directory.
- Project reports currently contain environment inventories and planning, not the final chemistry report.
- Host: Windows 11, Python 3.12.10, RAM 15.69 GB, Intel Iris Xe, no NVIDIA CUDA; Conda, uv, Docker were not found in PATH during prior inspection. C: has about 125 GB free at last measurement.
- No project packages have been installed, no additional weights downloaded, and no project model inference run.
- Solar Pro 4 quota is reported exhausted; do not call it. Final report must wait for user confirmation when all other work is complete.

## Completed now

- Read existing README, model/environment analysis, logs, and professor Skill/reference.
- Verified `main`, `origin`, and remote currently has no published branch (read-only).
- Created project management docs: `AGENTS.md`, `PROJECT_PLAN.md`, `PROGRESS.md`.
- Ongoing next: harden Skill for Solar Pro 4-only final prose, record workspace audit, then make isolated-environment/prototype progress that needs no large download or system change.

## Current blockers / gates

- No Git author identity is configured. Avoid committing using the OS-generated `minal@DESKTOP-...` identity; configure a project-local nonpersonal identity or obtain the user's preferred commit identity before first commit.
- Admin/system setup for WSL2/Docker may be needed for container/Linux-only models; stop for confirmation if required.
- Large official model assets and paid Gemini API calls require confirmation before download/use.
- Final drug selection and final Solar Pro 4 report generation require user confirmation.

## Next actions

1. Make report provenance explicit in the Skill and add a checklist for actual model runs.
2. Inspect current model code paths and create project-owned adapter interfaces/CLI without editing model clones.
3. Start with DRFP and locally available rxn_yields assets; estimate package and compute requirements before environment creation.
4. Ask for approval only when a stated confirmation gate is reached; continue independent local analysis meanwhile.
