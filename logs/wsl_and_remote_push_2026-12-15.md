# WSL readiness and authorized remote push

Date: 2026-12-15 (Asia/Seoul)

## Windows / WSL status checks

- `Win32_OperatingSystem.Caption`: Microsoft Windows 11 Home; version `10.0.26300`, build 26300, SKU 101. Registry `EditionID=Core` confirms Home; `ProductName=Windows 10 Home` is stale/inconsistent with CIM and should not be used as the OS caption.
- CPU: Intel Core i5-1334U. `Win32_ComputerSystem.HypervisorPresent=True`; `Win32_Processor.VirtualizationFirmwareEnabled=False`, `SecondLevelAddressTranslationExtensions=False`, and `VMMonitorModeExtensions=False`. Firmware readiness remains uncertain because the readings conflict with the active hypervisor/VBS status. No BIOS setting was changed.
- `wsl --version`, `wsl --status`, and `wsl --list --online` failed with exit code 1 and the Windows message that WSL is not installed. Ubuntu is not registered.
- `Get-WindowsOptionalFeature -Online -FeatureName Microsoft-Windows-Subsystem-Linux,VirtualMachinePlatform` was first attempted with a comma-separated name list and returned a PowerShell parameter-binding error. Retried separately per feature; both queries returned `The requested operation requires elevation`. No UAC/elevation dialog was opened, no Windows feature was changed, no WSL install was started, and no reboot was requested.
- Correct elevated commands are recorded in `report/wsl2_docker_install_preparation.md`; installation remains pending a user-present elevated session. Do not try to bypass UAC or change firmware settings.
- Current Docker Desktop requirements page lists Windows 11 Enterprise, Pro, or Education (23H2/build 22631 or later), not Home. This host is Home, so Docker Desktop compatibility is not officially established by that page. Investigate the official Docker Engine-in-Ubuntu-on-WSL route after WSL is available; installation inside Ubuntu requires its own package-management/sudo work.

## Authorized GitHub push

- Before push, checked branch `main`, clean worktree, `git diff --check`, ignored paths, tracked filenames, and all reachable Git objects. Tracked-source scan found no credential/private-key/user-absolute-path matches; no reachable Git object exceeded 5 MB. External repositories, reference assets, virtual environments, model files and caches were not tracked.
- `git ls-remote --heads origin` showed no existing branch. Ran `git push -u origin main` with terminal prompts disabled; exit code 0.
- Verified remote `refs/heads/main` points to `a6d70dadd5c36c55032d22277ede720143a7edba`. The push contained the local commits through `a6d70da`.
- No additional commits after this push have been uploaded.
