# Execution and system readiness check

Date: 2026-12-15 (Asia/Seoul)

## Actual completion and model state

| Model | Installation/assets | Actual execution evidence | Current classification |
|---|---|---|---|
| DRFP | Isolated CPU environment and official dataset present | 225 stored held-out predictions; recomputed MAE 20.804731 pp | Benchmark successful; not a target-drug yield |
| Yield-BERT | Isolated CPU PyTorch environment and official checkpoint present | 1,188 stored held-out predictions; recomputed MAE 4.209542 pp | Benchmark successful; not a target-drug yield |
| AiZynthFinder | Isolated CPU environment; official assets checksum-verified | Acetophenone non-drug smoke run produced a solved one-step route | Smoke inference successful; no target drug run |
| SynthEx | Frozen Python environment installed; no weights required for local CLI checks | Reaction/route validation, transforms and schema export passed. Offline demo failed at checkpoint digest check on Windows. | Partial CLI success; no accepted planner output |
| Parrot | Five official archives downloaded, CRC-checked and extracted | No model inference | Not run; WSL2/Linux environment absent |
| ASKCOS | Official v1/v2 archives downloaded, hashed, tar-checked and extracted | No service startup or inference | Assets ready; not installed/run; WSL2/Docker absent |

DRFP and Yield-BERT metrics were recalculated against their saved `y_true` and `y_pred` rows. No held-out result is represented as target-specific model output. The existing AiZynthFinder smoke input is acetophenone and is not a drug candidate.

## ASKCOS extraction and integrity

- v1 archive SHA-256: `409d8be4a95bac701021e799d3c4af1b65fcf7e993b09d00402b114fd59426ce`; extracted tree: 8 files / 155,027,017 bytes. `model.json`, `weights.h5`, solvent-score CSV and four pickle dictionaries are present.
- v2 archive SHA-256: `128fa5ef4a03f7bae971c1b72be563dfe3c8b7f0636c46a873d7b1d6431e82bc`; extracted tree: 27 files / 3,128,613,535 bytes across stage0-stage3 resource trees.
- Both original archives remain in the ignored model checkout. Each was previously verified against HTTP size/ETag, SHA-256, complete tar listing and safe member paths before extraction. Extraction used Python `tarfile` with path/link checks. No re-download occurred.

## SynthEx hash failure investigation

Pinned source is `e4ff392ef0e9bdd58799922444901d6e76e5e6fd`. The upstream checkpoint writer computes a digest and writes JSON with `Path.write_text()`; the subsequent digest reader hashes raw bytes. On Windows, default text newline conversion can change LF to CRLF, making the immediate raw-byte digest differ. The upstream README states Windows is untested and identifies macOS/Ubuntu as tested platforms. Do not change or bypass the digest check. Planned resolution is to execute unchanged upstream code in Linux/WSL and revalidate the demo there; this cause is evidence-backed but the Linux fix remains unverified until run.

## Background work and host capacity

- No active Python, tar, WSL, Docker or Git model/download job was observed at the check time; only unrelated Windows shell/start-menu processes appeared.
- WSL commands report no installed WSL subsystem/distribution. Docker CLI is absent. No install, reboot, BIOS modification or elevated command was run.
- Host reports 16.85 GB RAM (~15.69 GiB as reported by prior inventory), Intel Iris Xe, no NVIDIA CUDA, Windows build 26300. Hyper-V/VBS is reported active, but WMI firmware/SLAT flags were false. This conflicting read-only evidence does not establish whether firmware virtualization needs changing. The online optional-feature query failed for lack of elevation.
- Most recent free C: space observation was approximately 106 GiB. Running models should remain sequential due to RAM limits.

## Errors, retries and handling

- A PowerShell one-liner intended to compute expected-file missing counts used Python-style `(if ...)` syntax and failed with a command-not-found parser error. It was corrected by listing directories and files separately; the actual extracted counts and required v1 files were then inspected successfully. No files were altered by the failed read.
- A repeated verbose per-member tar listing had previously been inefficient and invoked with an invalid pattern; the archives had already passed a complete `tar -tzf` check and independent Python metadata/path checks. No archive was deleted or redownloaded.
- SynthEx's offline demo failure and upstream newline/digest investigation are detailed in `logs/synthex_demo_2026-12-15.md`.

## Next action / system gate

Before any WSL installation, administrator feature change or reboot, obtain user confirmation. Recommended elevated PowerShell read-only check:

```powershell
'Microsoft-Windows-Subsystem-Linux','VirtualMachinePlatform' | ForEach-Object {
    Get-WindowsOptionalFeature -Online -FeatureName $_ | Select-Object FeatureName,State
}
```

After confirmation, the official Ubuntu 24.04 setup command is `wsl --install -d Ubuntu-24.04`; it may enable Windows features and require a reboot. Then verify `wsl --version` and `wsl --list --verbose`. Docker Desktop and model CPU tests remain subsequent gated/sequential steps.
