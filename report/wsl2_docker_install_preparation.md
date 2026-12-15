# WSL2 Ubuntu / Docker Desktop installation preparation

Updated: 2026-12-14 (Asia/Seoul)

## Current machine checks

- `wsl --status` and `wsl --list --verbose` report that WSL is not installed.
- Windows registry reports ProductName `Windows 10 Home`, DisplayVersion 2009, build 26300. The user environment identifies Windows 11; confirm the actual edition/build with `winver` and Settings before installation.
- CPU: Intel Core i5-1334U (13th generation); RAM: 15.69 GiB. Docker's published WSL requirements include 8 GB RAM. C: free space was about 114.5 GiB when these installers were prepared.
- WMI `Win32_Processor` returned `VirtualizationFirmwareEnabled=False` and `SecondLevelAddressTranslationExtensions=False`. Verify firmware virtualization status in BIOS/UEFI; current WMI values do not confirm WSL2 readiness.
- `Get-WindowsOptionalFeature -Online` for WSL and VirtualMachinePlatform failed with `The requested operation requires elevation`. No elevated query or system change was performed.
- BIOS/UEFI VT-x change and restart confirmation remain pending. WSL feature activation, Ubuntu registration, and restart have not been performed.

## Official installers prepared

Both files are stored in ignored `.cache/installers/` and have not been executed.

| File | Official source | Size | SHA-256 | Authenticode |
|---|---|---:|---|---|
| Docker Desktop Windows x86-64 installer | https://desktop.docker.com/win/main/amd64/Docker%20Desktop%20Installer.exe | 605,010,864 bytes | `2316010b90643b9b762b57bb3b1711994a1b508478513d24cb63d6b24a9e2862` | Valid, Docker Inc |
| WSL x64 MSI 3.0.5.0 | https://github.com/microsoft/WSL/releases/download/3.0.5/wsl.3.0.5.0.x64.msi | 367,788,032 bytes | `2313efc5873e3f8552f42e77f950fabd913c0289078fa89d2100f3421a525eaa` | Valid, Microsoft Corporation |

The Docker installer HEAD request returned HTTP 200 and Last-Modified `Thu, 10 Dec 2026 08:53:51 GMT`. The Microsoft/WSL GitHub Releases API reported latest stable tag `3.0.5`. Re-check version and signature before installation.

## Remaining setup sequence

1. Confirm and, if needed, enable Intel Virtualization Technology (VT-x) in BIOS/UEFI. Do not save the firmware setting or restart until the user confirms that system change and any required restart.
2. In administrator PowerShell, install WSL and Ubuntu using the current Microsoft instructions, such as `wsl --install -d Ubuntu`. Microsoft says this enables required Windows features and may require a restart. Get a separate user confirmation before restarting.
3. After restart, verify `wsl --version` and `wsl --list --verbose`, then complete Ubuntu's first-run account setup. Never record the Linux password.
4. Once WSL2 is available, install Docker Desktop in per-user mode and select its WSL2 backend. Review Docker terms before accepting them.
5. Build the ASKCOS CPU service image from its official repository and run its official weight downloader. Check storage and file hashes first.

Official references: [Docker Desktop install for Windows](https://docs.docker.com/desktop/setup/install/windows-install/) and [Microsoft WSL installation guide](https://learn.microsoft.com/en-us/windows/wsl/install). Docker currently lists WSL 2.1.5+, SLAT, at least 8 GB RAM and hardware virtualization among the WSL backend requirements. Microsoft documents Windows 10 build 19041+ or Windows 11, administrator access for WSL installation, Ubuntu registration, and possible restart.

## Model-specific implications

- ASKCOS context_recommender README offers a local Docker image build and CPU service. Its official downloader fetches `v1.tar.gz` and `v2.tar.gz` from Dropbox; exact sizes remain to be checked. Native Windows is not its documented execution path.
- Parrot's `envs_cpu.yaml` pins Linux x86-64, Python 3.7.15 and CPU PyTorch 1.13.1, with old dependencies. Do not use the CUDA `envs.yaml` on this host. The five official model/data archives are already downloaded, CRC-verified and extracted in the ignored Parrot clone. Once WSL is approved, prepare a separate Linux CPU environment and run its documented inference command.
- WSL cannot be used until the firmware/Windows virtualization prerequisites are verified and required system setup is approved. Continue Windows CPU model work in the meantime.
