# WSL post-install verification attempt

Date: 2026-12-15 (Asia/Seoul)

## Commands and observations

- Ran `wsl --version`; exit code 1. Windows emitted its WSL-not-installed message and pointed to `wsl --install`.
- Ran `wsl --list --verbose`; exit code 1 with the same message. No Ubuntu distribution is currently available to invoke from this session.
- `Get-Command docker` returned no executable on PATH. Windows still reports the previously confirmed Windows 11 Home host.
- `Get-PSDrive C` reported 110,703,710,208 bytes free (about 110.7 GB decimal / 103.1 GiB).

## Work not repeated

- Existing ASKCOS model archives/extracted assets, Parrot archives/checkpoints, SynthEx source and its existing Windows environment are present; no model files were deleted or downloaded again.
- No WSL/Docker setup or model inference was attempted because WSL CLI itself is unavailable. Previous actual results remain the only evidence: AiZynthFinder candidate search, DRFP/Yield-BERT reference benchmarks, and the earlier Windows SynthEx demo failure. ASKCOS and Parrot have no actual inference result.
- No elevation prompt, BIOS operation, or restart was triggered. Verify that WSL installation completed and the Ubuntu distro was initialized in the current Windows user session before proceeding. If `wsl.exe` still reports this error, the earlier install may have been performed under a different Windows account or the distro registration may not have completed; this is an investigation hypothesis, not an established cause.

## Result

WSL2/Ubuntu 24.04 installation is **not verified** from this session. The Linux model-run gates remain closed. Follow-up should first capture `wsl --status`, `wsl --list --verbose`, and `wsl -d Ubuntu-24.04 --exec sh -lc 'cat /etc/os-release; uname -a; systemctl is-system-running'` from the account where Ubuntu was installed. Do not reinstall until the existing installation state is understood.
