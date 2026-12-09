#!/usr/bin/env bash
# GCP runner for the migration ladder. Each invocation owns one output directory.
set -euo pipefail

root=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
cd "$root"
export R1A_M10_INPUTS="${R1A_M10_INPUTS:-$HOME/p3math}"
export PYTHONPATH="$root/code"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ladder_python="${LADDER_PYTHON:-$R1A_M10_INPUTS/M10_v23/.venv/bin/python3}"
workers="${LADDER_WORKERS:-$(nproc)}"
mode="${LADDER_MODE:-full}"
shard_index="${LADDER_SHARD_INDEX:-0}"
shard_count="${LADDER_SHARD_COUNT:-1}"
run_id="${LADDER_RUN_ID:-$(date -u +%Y%m%dT%H%M%SZ)_${shard_index}of${shard_count}}"
mkdir -p gcp/runs
run_dir="$root/gcp/runs/$run_id"
mkdir "$run_dir"
exec > "$run_dir/pipeline.log" 2>&1

finish() {
    status=$?
    trap - EXIT
    printf 'PIPELINE_EXIT rc=%s %s\n' "$status" "$(date -Is)"
    if [[ "${LADDER_NO_POWEROFF:-0}" != 1 ]]; then
        sudo -n poweroff || {
            printf 'POWEROFF_ERROR %s\n' "$(date -Is)"
            if [[ "$status" == 0 ]]; then status=1; fi
        }
    fi
    exit "$status"
}
trap finish EXIT
trap 'exit 130' INT
trap 'exit 143' TERM

printf 'PIPELINE_START %s mode=%s workers=%s shard=%s/%s\n' \
    "$(date -Is)" "$mode" "$workers" "$shard_index" "$shard_count"
"$ladder_python" --version
sha256sum -c gcp/code.sha256
(cd "$R1A_M10_INPUTS" && sha256sum -c "$root/gcp/m10_params.sha256")
"$ladder_python" -m p3m.ladder_calibration > "$run_dir/calibration.csv" 2> "$run_dir/calibration.log"
"$ladder_python" -m pytest -q -p no:cacheprovider --basetemp "$run_dir/pytest" tests/test_ladder.py
/usr/bin/time -v "$ladder_python" -u -m runs.ladder --mode "$mode" --workers "$workers" \
    --shard-index "$shard_index" --shard-count "$shard_count" --output "$run_dir/data"
find "gcp/runs/$run_id/data" -type f -print0 | sort -z | xargs -0 sha256sum > "$run_dir/results.sha256"
sha256sum -c "$run_dir/results.sha256"
