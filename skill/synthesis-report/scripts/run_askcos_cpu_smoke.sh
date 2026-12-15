#!/usr/bin/env bash
# Reproducible ASKCOS CPU service smoke test using already-verified local weights.
set -Eeuo pipefail

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
REPO="$PROJECT_ROOT/models/context_recommender"
MODEL_DIR="$REPO/app/resources/models/context"
RESULT_DIR="$PROJECT_ROOT/results/model_smoke_tests/askcos"
LOG_DIR="$PROJECT_ROOT/logs"
RUN_ID="$(date -u +%Y%m%d_%H%M%S)_$$"
IMAGE="local/context_recommender:1.0-cpu-d3422bf"
ASKCOS_COMMIT="d3422bf7681d6dd62abec214ac2ddbb319d6031f"
CONTAINER="askcos_context_recommender_smoke_$RUN_ID"
REQUEST_SOURCE="${1:-$PROJECT_ROOT/skill/synthesis-report/inputs/askcos_readme_v2_fp_smoke.json}"
RUN_LABEL="${2:-readme_v2_fp}"
[[ "$RUN_LABEL" =~ ^[A-Za-z0-9_-]+$ ]] || { echo "Invalid run label: $RUN_LABEL" >&2; exit 2; }
REQUEST="$RESULT_DIR/${RUN_LABEL}_request_$RUN_ID.json"
RESPONSE="$RESULT_DIR/${RUN_LABEL}_response_$RUN_ID.json"
HEALTH="$RESULT_DIR/${RUN_LABEL}_health_$RUN_ID.json"
BUILD_LOG="$LOG_DIR/askcos_docker_build_$RUN_ID.log"
SERVICE_LOG="$LOG_DIR/askcos_docker_service_$RUN_ID.log"
RESOURCE_LOG="$LOG_DIR/askcos_docker_resources_$RUN_ID.log"
STATUS="$RESULT_DIR/status_$RUN_ID.json"
LOW_MEM_MARKER="$STATUS.lowmem"
started=0
recorded_stop=0
monitor_pid=""

mkdir -p "$RESULT_DIR" "$LOG_DIR"
[[ -s "$REQUEST_SOURCE" ]] || { echo "Missing request file: $REQUEST_SOURCE" >&2; exit 4; }
write_status() {
  local state="$1" detail="$2"
  printf '{"status":"%s","detail":"%s","source_commit":"%s","image":"%s","image_id":"%s","container":"%s","build_log":"%s","service_log":"%s","resource_log":"%s","request":"%s","response":"%s","response_sha256":"%s"}\n' \
    "$state" "$detail" "$ASKCOS_COMMIT" "$IMAGE" "${IMAGE_ID:-unknown}" "$CONTAINER" "${BUILD_LOG#$PROJECT_ROOT/}" "${SERVICE_LOG#$PROJECT_ROOT/}" \
    "${RESOURCE_LOG#$PROJECT_ROOT/}" "${REQUEST#$PROJECT_ROOT/}" "${RESPONSE#$PROJECT_ROOT/}" "${3:-}" > "$STATUS"
}
cleanup() {
  local rc=$?
  if [[ -n "$monitor_pid" ]]; then
    kill "$monitor_pid" >/dev/null 2>&1 || true
    wait "$monitor_pid" >/dev/null 2>&1 || true
  fi
  if [[ "$started" == 1 ]]; then
    docker logs "$CONTAINER" > "$SERVICE_LOG" 2>&1 || true
    docker rm -f "$CONTAINER" >/dev/null 2>&1 || true
  fi
  if [[ -s "$LOW_MEM_MARKER" ]]; then
    write_status "failed_low_memory" "$(cat "$LOW_MEM_MARKER")"
    recorded_stop=1
  fi
  if [[ $rc -ne 0 && "$recorded_stop" != 1 ]]; then
    write_status "failed" "exit_code_$rc"
  fi
  exit "$rc"
}
trap cleanup EXIT
if ! command -v docker >/dev/null 2>&1 || ! docker info >/dev/null 2>&1; then
  echo "Docker daemon unavailable or current user lacks Docker access." >&2
  exit 3
fi
for required in "$MODEL_DIR/v1/model.json" "$MODEL_DIR/v1/weights.h5" "$MODEL_DIR/v1/ehs_solvent_scores.csv"; do
  [[ -s "$required" ]] || { echo "Missing verified ASKCOS asset: $required" >&2; exit 4; }
done
for stage in stage0 stage1 stage2 stage3; do
  [[ -d "$MODEL_DIR/v2/$stage" ]] || { echo "Missing ASKCOS v2 folder: $stage" >&2; exit 4; }
  find "$MODEL_DIR/v2/$stage" -type f -print -quit | grep -q . || { echo "No files in ASKCOS v2 $stage" >&2; exit 4; }
done
for required in \
  "$MODEL_DIR/v2/stage0/reagents_list_minocc100.json" \
  "$MODEL_DIR/v2/stage1/fp_multicategorical_50_input_reagents_fplength2048_fpradius3/model-densegraph-04-4.27.hdf5.final-tf.20191118" \
  "$MODEL_DIR/v2/stage2/50_temperature_regression_fp_baseline_fp2048/model-densegraph-40-0.02.hdf5.final-tf.20191118" \
  "$MODEL_DIR/v2/stage3/50_amount_regression_fp_baseline_fp2048/model-densegraph-48-0.00.hdf5.final-tf.20191118" \
  "$MODEL_DIR/v2/stage3/50_amount_reactant_regression_fp_baseline_fp2048_dense512/model-densegraph-04-0.05.hdf5.final-tf.20191118"; do
  [[ -s "$required" ]] || { echo "Missing FP-small model file: $required" >&2; exit 4; }
done

available_kib="$(awk '/^MemAvailable:/ {print $2}' /proc/meminfo)"
total_kib="$(awk '/^MemTotal:/ {print $2}' /proc/meminfo)"
if [[ -n "$available_kib" && "$available_kib" -lt 4194304 ]]; then
  write_status "not_run_low_memory" "MemAvailable_below_4_GiB"
  recorded_stop=1
  exit 8
fi
if [[ -z "$total_kib" ]] || [[ "$total_kib" -lt 5242880 ]]; then
  write_status "not_run_low_memory" "WSL_total_RAM_below_5_GiB_or_unavailable"
  recorded_stop=1
  exit 8
fi
# Reserve 2 GiB for the WSL kernel, Docker daemon, and other user processes;
# cap the ASKCOS container at 6 GiB even if WSL is later given more RAM.
container_memory_kib=$(( total_kib - 2097152 ))
(( container_memory_kib > 6291456 )) && container_memory_kib=6291456
container_memory_mib=$(( container_memory_kib / 1024 ))
if [[ "$container_memory_mib" -lt 3072 ]]; then
  write_status "not_run_low_memory" "safe_container_limit_below_3_GiB"
  recorded_stop=1
  exit 8
fi
docker_root="$(docker info --format '{{.DockerRootDir}}')"
docker_free_kib="$(df -Pk "$docker_root" | awk 'NR==2 {print $4}')"
if [[ -n "$docker_free_kib" && "$docker_free_kib" -lt 20971520 ]]; then
  write_status "not_run_low_disk" "Docker_storage_below_20_GiB_free"
  recorded_stop=1
  exit 8
fi

write_status "running" "preflight_passed_build_starting"
printf 'Phase=build; UTC=%s; RAM=\n' "$(date -u +%FT%TZ)" | tee "$BUILD_LOG"
free -h | tee -a "$BUILD_LOG"
df -h "$PROJECT_ROOT" | tee -a "$BUILD_LOG"
cd "$REPO"
if docker image inspect "$IMAGE" >/dev/null 2>&1; then
  existing_commit="$(docker image inspect --format '{{ index .Config.Labels "org.opencontainers.image.revision" }}' "$IMAGE")"
  if [[ "$existing_commit" != "$ASKCOS_COMMIT" ]]; then
    echo "Existing image tag has no matching source-commit label; refusing to use it." >&2
    exit 5
  fi
  echo "Reusing image with verified source commit $existing_commit." | tee -a "$BUILD_LOG"
else
  build_ok=0
  if docker buildx version >/dev/null 2>&1; then
    for attempt in 1 2; do
      echo "BuildKit Docker build attempt $attempt/2; cached layers are retained for retry." | tee -a "$BUILD_LOG"
      if DOCKER_BUILDKIT=1 BUILDKIT_PROGRESS=plain timeout --signal=TERM --kill-after=30s 3600s \
          docker build --label "org.opencontainers.image.revision=$ASKCOS_COMMIT" -f Dockerfile -t "$IMAGE" . 2>&1 | tee -a "$BUILD_LOG"; then
        build_ok=1
        break
      fi
      sleep 5
    done
  else
    # Ubuntu's docker.io package may omit the separately packaged buildx plugin.
    # Use Docker's built-in legacy builder without sudo or installing system packages.
    echo "Docker buildx is unavailable; falling back to the built-in legacy builder." | tee -a "$BUILD_LOG"
    if DOCKER_BUILDKIT=0 timeout --signal=TERM --kill-after=30s 3600s \
        docker build --label "org.opencontainers.image.revision=$ASKCOS_COMMIT" -f Dockerfile -t "$IMAGE" . 2>&1 | tee -a "$BUILD_LOG"; then
      build_ok=1
    fi
  fi
  if [[ "$build_ok" != 1 ]]; then
    echo "Docker build failed after two attempts; see $BUILD_LOG" >&2
    exit 7
  fi
fi
IMAGE_ID="$(docker image inspect --format '{{.Id}}' "$IMAGE")"

docker run -d --memory="${container_memory_mib}m" --cpus=2 --name "$CONTAINER" -p 127.0.0.1:9901:9901 \
  -v "$REPO/app/resources:/app/context_recommender/app/resources" "$IMAGE" >/dev/null
started=1
monitor_resources() {
  while [[ "$(docker inspect --format '{{.State.Running}}' "$CONTAINER" 2>/dev/null || true)" == "true" ]]; do
    printf 'UTC=%s\n' "$(date -u +%FT%TZ)"
    free -h
    docker stats --no-stream --format 'container={{.Name}} memory={{.MemUsage}} cpu={{.CPUPerc}}' "$CONTAINER" 2>&1 || true
    available_now_kib="$(awk '/^MemAvailable:/ {print $2}' /proc/meminfo)"
    if [[ -n "$available_now_kib" && "$available_now_kib" -lt 2097152 ]]; then
      echo "Host MemAvailable below 2 GiB at $(date -u +%FT%TZ); stopping ASKCOS container." | tee -a "$RESOURCE_LOG"
      echo "MemAvailable_below_2_GiB" > "$LOW_MEM_MARKER"
      docker stop --time 10 "$CONTAINER" >/dev/null 2>&1 || true
      break
    fi
    sleep 15
  done
}
monitor_resources > "$RESOURCE_LOG" 2>&1 &
monitor_pid=$!

ready=0
for attempt in $(seq 1 180); do
  [[ -s "$LOW_MEM_MARKER" ]] && break
  if curl --silent --show-error --fail --max-time 10 http://127.0.0.1:9901/health > "$HEALTH"; then
    ready=1
    break
  fi
  sleep 5
done
if [[ -s "$LOW_MEM_MARKER" ]]; then
  write_status "failed_low_memory" "$(cat "$LOW_MEM_MARKER")"
  recorded_stop=1
  exit 8
fi
if [[ "$ready" != 1 ]]; then
  echo "ASKCOS health endpoint did not become ready within 15 minutes." >&2
  docker logs "$CONTAINER" >&2 || true
  exit 6
fi

cp "$REQUEST_SOURCE" "$REQUEST"
python3 -m json.tool "$REQUEST" >/dev/null
curl --progress-bar --show-error --fail --max-time 600 --retry 2 --retry-all-errors \
  --retry-delay 5 --retry-max-time 1200 \
  http://127.0.0.1:9901/api/v2/condition/FP \
  --header 'Content-Type: application/json' --request POST \
  --data-binary "@$REQUEST" --output "$RESPONSE"
python3 -m json.tool "$RESPONSE" >/dev/null
response_sha256="$(sha256sum "$RESPONSE" | awk '{print $1}')"
write_status "success" "health_and_v2_fp_inference_completed" "$response_sha256"
docker logs "$CONTAINER" > "$SERVICE_LOG" 2>&1 || true
echo "ASKCOS inference succeeded ($RUN_LABEL): ${RESPONSE#$PROJECT_ROOT/}"
