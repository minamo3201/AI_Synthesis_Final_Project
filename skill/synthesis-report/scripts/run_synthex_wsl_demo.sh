#!/usr/bin/env bash
set -Eeuo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
REPO="$ROOT/models/synthex-run"
LOG="$ROOT/logs/synthex_wsl_demo_2026-12-15.log"
UV="$HOME/.local/bin/uv"
UV_VERSION="0.12.9"
ENV_PREFIX="$HOME/envs/synthex"
RUN_OUT="$ROOT/results/model_smoke_tests/synthex_wsl_demo_2026-12-15"

mkdir -p "$HOME/.local/bin" "$HOME/.local/share/uv/python" "$HOME/.cache/uv" "$HOME/envs" "$ROOT/logs"
exec > >(tee -a "$LOG") 2>&1
echo "start=$(date -Is)"
echo "os=$( . /etc/os-release; printf '%s' "$PRETTY_NAME" )"
echo "repo_commit=$(git -C "$REPO" rev-parse HEAD)"
echo "memory=$(awk '/MemAvailable/ {print $2 " kB"}' /proc/meminfo)"
echo "disk=$(df -h "$HOME" "$ROOT" | tail -n +2)"

if [[ ! -x "$UV" ]] || [[ "$("$UV" --version 2>/dev/null | awk '{print $2}')" != "$UV_VERSION" ]]; then
    installer="$HOME/.cache/uv-install-${UV_VERSION}.sh"
    curl -fL --retry 3 --retry-delay 5 --connect-timeout 20 --max-time 300 \
        --progress-bar "https://astral.sh/uv/${UV_VERSION}/install.sh" -o "$installer"
    UV_INSTALL_DIR="$HOME/.local/bin" UV_NO_MODIFY_PATH=1 sh "$installer"
fi
"$UV" --version

export UV_PROJECT_ENVIRONMENT="$ENV_PREFIX"
export UV_PYTHON_INSTALL_DIR="$HOME/.local/share/uv/python"
export UV_CACHE_DIR="$HOME/.cache/uv"
timeout --signal=TERM --kill-after=30 1800 "$UV" sync --project "$REPO" --frozen --python 3.11

if [[ -e "$RUN_OUT" ]]; then
    echo "Refusing to overwrite existing output: $RUN_OUT" >&2
    exit 2
fi
timeout --signal=TERM --kill-after=15 120 "$UV" run --project "$REPO" --frozen --no-sync \
    python "$REPO/demo/run_demo.py" --output "$RUN_OUT"
timeout --signal=TERM --kill-after=15 60 "$UV" run --project "$REPO" --frozen --no-sync \
    synthex validate-run "$RUN_OUT"
echo "finish=$(date -Is)"
