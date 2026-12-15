# WSL2 Ubuntu / Docker Desktop installation preparation

Updated: 2026-12-15 (Asia/Seoul)

## Current machine checks

- `wsl --status` and `wsl --list --verbose` report that WSL is not installed.
- User environment identifies Windows 11, build 26300; an earlier registry query returned the stale-looking ProductName `Windows 10 Home` / DisplayVersion 2009. Treat the edition as unresolved until confirmed in Settings or `winver`. Docker's current published Windows WSL-backend requirements list Windows 11 Enterprise, Pro, or Education 23H2 build 22631+, and do not list Home. If this machine is Home, official Docker Desktop support is not established by that requirements page.
- CPU: Intel Core i5-1334U (13th generation); RAM: 15.69 GiB. Docker's published WSL requirements include 8 GB RAM. Latest observed C: free space was about 106 GiB.
- WMI `Win32_Processor` returned `VirtualizationFirmwareEnabled=False` and `SecondLevelAddressTranslationExtensions=False`, while `Win32_ComputerSystem.HypervisorPresent=True` and systeminfo reported VBS/hypervisor active. These signals conflict; firmware capability/readiness remains unconfirmed. Do not change BIOS/UEFI settings based only on the WMI flags.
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
2. In elevated PowerShell, run this read-only query for both features (the cmdlet accepts one `FeatureName` per invocation):

   ```powershell
   'Microsoft-Windows-Subsystem-Linux','VirtualMachinePlatform' | ForEach-Object {
       Get-WindowsOptionalFeature -Online -FeatureName $_ | Select-Object FeatureName,State
   }
   ```

   After inspecting the states, run the approved system installation command `wsl --install -d Ubuntu-24.04`. Microsoft says this enables required Windows features and may require a restart; stop and ask before restarting.
3. After restart, verify `wsl --version` and `wsl --list --verbose`, then complete Ubuntu's first-run account setup. Never record the Linux password.
4. Windows 11 Home is outside the editions listed on Docker Desktop's current Windows requirements page. Prefer investigating Docker Engine installed from Docker's official Ubuntu apt repository inside Ubuntu 24.04 WSL. Docker Engine's official Ubuntu instructions explicitly support 64-bit Ubuntu Noble 24.04. This path does not require Docker Desktop, but installing packages and starting the Linux service require Ubuntu `sudo` privileges. Current Ubuntu WSL installations support systemd; verify `systemctl` inside the actual distro before relying on persistent service startup. Official references: [Docker Engine on Ubuntu](https://docs.docker.com/engine/install/ubuntu/) and [systemd in WSL](https://learn.microsoft.com/en-us/windows/wsl/systemd).
5. After Docker Engine is available, build the ASKCOS CPU service image from its official repository. Its required model archives have already been downloaded, hash-verified, tar-checked and extracted under ignored model resources; do not fetch them again unless source startup checks prove a required file is absent. Run Parrot separately to control memory.

Docker Engine setup has not been run. Before changing the distro, record available memory/disk and existing package/service state. Use Docker's official apt repository steps rather than the convenience script; the repository setup and packages are system-level changes inside Ubuntu and should be logged. Keep running the daemon and model processes sequentially because host RAM is limited.

Official references: [Docker Desktop install for Windows](https://docs.docker.com/desktop/setup/install/windows-install/) and [Microsoft WSL installation guide](https://learn.microsoft.com/en-us/windows/wsl/install). Microsoft documents Windows 10 build 19041+ or Windows 11, administrator access for WSL installation, Ubuntu registration, and possible restart. New distributions installed using `wsl --install` default to WSL2.

## Model-specific implications

- ASKCOS context_recommender README offers a local Docker image build and CPU service. Its official v1/v2 archives are already downloaded, SHA-256-verified, tar-checked and extracted under ignored model resources (v1 8 files / 155,027,017 bytes; v2 27 files / 3,128,613,535 bytes). Native Windows is not its documented execution path.
- Parrot's `envs_cpu.yaml` pins Linux x86-64, Python 3.7.15 and CPU PyTorch 1.13.1, with old dependencies. Do not use the CUDA `envs.yaml` on this host. The five official model/data archives are already downloaded, CRC-verified and extracted in the ignored Parrot clone. Once WSL is approved, prepare a separate Linux CPU environment and run its documented inference command.
- WSL cannot be used until the firmware/Windows virtualization prerequisites are verified and required system setup is approved. Hypervisor-present and WMI firmware flags conflict; do not assume the BIOS needs changing. Continue Windows CPU model work in the meantime.
