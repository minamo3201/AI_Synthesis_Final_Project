#!/usr/bin/env bash
set -Eeuo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
LOG="$ROOT/logs/parrot_wsl_environment_2026-12-15.log"
MICROMAMBA="$HOME/.local/bin/micromamba"
MAMBA_ROOT="$HOME/.local/share/mamba"
ENV_PREFIX="$HOME/envs/parrot_cpu"
ENV_FILE="$ROOT/skill/synthesis-report/environments/parrot-wsl-cpu.yaml"
export MAMBA_ROOT_PREFIX="$MAMBA_ROOT"

mkdir -p "$HOME/.local/bin" "$MAMBA_ROOT" "$HOME/envs" "$ROOT/logs"
exec > >(tee -a "$LOG") 2>&1
echo "start=$(date -Is)"
echo "os=$( . /etc/os-release; printf '%s' "$PRETTY_NAME" )"
echo "kernel=$(uname -a)"
echo "memory=$(awk '/MemAvailable/ {print $2 " kB"}' /proc/meminfo)"
echo "disk=$(df -h "$HOME" "$ROOT" | tail -n +2)"

if [[ ! -x "$MICROMAMBA" ]]; then
    tmp="$HOME/.cache/micromamba-linux-64.tar.bz2"
    mkdir -p "$(dirname "$tmp")"
    curl -fL --retry 3 --retry-delay 5 --connect-timeout 20 --max-time 300 \
        --progress-bar https://micro.mamba.pm/api/micromamba/linux-64/latest -o "$tmp"
    python3 - "$tmp" "$HOME/.local" <<'PY'
import pathlib
import shutil
import sys
import tarfile

archive, destination = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
with tarfile.open(archive, mode="r:bz2") as bundle:
    member = bundle.getmember("bin/micromamba")
    if not member.isfile() or pathlib.PurePosixPath(member.name).is_absolute() or ".." in pathlib.PurePosixPath(member.name).parts:
        raise SystemExit("Unexpected micromamba archive member")
    target = destination / member.name
    target.parent.mkdir(parents=True, exist_ok=True)
    with bundle.extractfile(member) as source, target.open("wb") as output:
        shutil.copyfileobj(source, output)
target.chmod(0o755)
PY
fi
"$MICROMAMBA" --version

if [[ -x "$ENV_PREFIX/bin/python" ]]; then
    echo "environment_exists=$ENV_PREFIX"
else
    timeout --signal=TERM --kill-after=30 1800 \
        "$MICROMAMBA" create -y -p "$ENV_PREFIX" -f "$ENV_FILE"
fi

"$ENV_PREFIX/bin/python" --version
"$ENV_PREFIX/bin/python" -c 'import torch, rdkit, transformers; print("torch",torch.__version__,"cuda_available",torch.cuda.is_available()); print("rdkit",rdkit.__version__); print("transformers",transformers.__version__)'
echo "finish=$(date -Is)"
