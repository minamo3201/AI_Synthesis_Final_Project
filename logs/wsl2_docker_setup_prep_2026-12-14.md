# WSL2 / Docker Desktop preparation log

Date: 2026-12-14 Asia/Seoul

## Attempts and outcomes

- Ran `wsl --status` and `wsl --list --verbose`: WSL is not installed (prior environment inventory). No WSL command that installs, enables, or registers anything was run.
- Read OS/CPU data via `Get-ComputerInfo` and `Get-CimInstance Win32_Processor`: Windows reports ProductName `Windows 10 Home`, DisplayVersion `2009`, build `26300`; Intel Core i5-1334U, 15.69 GiB RAM. WMI reports both firmware virtualization and SLAT false; treat this as a blocker to verify in firmware/Windows settings.
- Tried `Get-WindowsOptionalFeature -Online -FeatureName Microsoft-Windows-Subsystem-Linux` and `...VirtualMachinePlatform`: both failed with `The requested operation requires elevation`. Did not rerun elevated or make system changes.
- Read official Docker docs and Microsoft WSL docs. Docker requirements include WSL 2.1.5+, virtualization/SLAT, and 8 GB RAM. Microsoft WSL installation requires administrator PowerShell and a restart. Source links are recorded in `report/wsl2_docker_install_preparation.md`.
- Official Docker Desktop installer HEAD: 200, 605,010,864 bytes; downloaded to ignored `.cache/installers/Docker Desktop Installer.exe`. SHA-256 `2316010b90643b9b762b57bb3b1711994a1b508478513d24cb63d6b24a9e2862`; Authenticode `Valid`, signer Docker Inc. Installer was not executed.
- GitHub API `https://api.github.com/repos/microsoft/WSL/releases/latest` returned WSL tag `3.0.5`, x64 MSI size 367,788,032 bytes. Downloaded official asset to ignored `.cache/installers/wsl.3.0.5.0.x64.msi`; SHA-256 `2313efc5873e3f8552f42e77f950fabd913c0289078fa89d2100f3421a525eaa`; Authenticode `Valid`, signer Microsoft Corporation. MSI was not executed.
- Initial available disk: 125,334,200,320 bytes. After package and installer acquisition, C: reported about 122,944,499,712 bytes free (114.5 GiB); no disk-space concern. RAM during model inference: 15.69 GiB total, 6.84 GiB available, 56% used.

## Pending gate

User was asked whether to change BIOS/UEFI Intel VT-x setting. No response has been recorded yet. Do not attempt BIOS/UEFI changes or reboot without explicit confirmation. WSL Windows feature state cannot be inspected without elevation; ask before that system-level operation too.
