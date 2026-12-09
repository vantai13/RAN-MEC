#!/usr/bin/env bash
# GCP runner for the migration ladder. Each invocation owns one output directory.
set -euo pipefail

root=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
cd "$root"
export R1A_M10_INPUTS="${R1A_M10_INPUTS:-$HOME/p3math}"
export PYTHONPATH="$root/code"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ladder_python="${LADDER_PYTHON:-$R1A_M10_INPUTS/M10_v23/.venv/bin/python3}"
pytest_inputs="${LADDER_PYTEST_INPUTS:-$root/pytest_inputs/p3math}"
workers="${LADDER_WORKERS:-30}"
mode="${LADDER_MODE:-pilot}"
panel="${LADDER_PANEL:-}"
timing_args=()
shard_index="${LADDER_SHARD_INDEX:-0}"
shard_count="${LADDER_SHARD_COUNT:-1}"
run_id="${LADDER_RUN_ID:-${panel:-$mode}_$(date -u +%Y%m%dT%H%M%SZ)_${shard_index}of${shard_count}}"
[[ "$run_id" =~ ^[a-zA-Z0-9][a-zA-Z0-9._-]*$ ]] || exit 2
mkdir -p gcp/runs
run_dir="$root/gcp/runs/$run_id"
mkdir "$run_dir"
exec > "$run_dir/pipeline.log" 2>&1

finish() {
    local status=$?
    trap - EXIT
    printf 'PIPELINE_EXIT rc=%s %s\n' "$status" "$(date -Is)"
    exit "$status"
}
trap finish EXIT
trap 'exit 130' INT
trap 'exit 143' TERM

printf 'PIPELINE_START %s mode=%s panel=%s workers=%s shard=%s/%s\n' \
    "$(date -Is)" "$mode" "${panel:-pilot}" "$workers" "$shard_index" "$shard_count"
if [[ ! "$workers" =~ ^([1-9]|[12][0-9]|30)$ ]]; then
    printf 'Specify LADDER_WORKERS between 1 and 30.\n' >&2
    exit 2
fi
panel_args=()
if [[ "${LADDER_TIMING_30:-0}" == 1 ]]; then
    [[ "$mode:$workers:$shard_count" == pilot:30:1 ]] || exit 2
    timing_args=(--timing-output "$run_dir/timing_extra")
fi
case "$mode:$panel" in
    pilot:) cells=7 ;;
    full:main_carmap) cells=324; panel_args=(--panel "$panel") ;;
    full:sensitivity) cells=461; panel_args=(--panel "$panel") ;;
    *) printf 'Use pilot without LADDER_PANEL or full with main_carmap or sensitivity.\n' >&2; exit 2 ;;
esac
if [[ ! "$shard_index" =~ ^(0|[1-9][0-9]{0,2})$ || ! "$shard_count" =~ ^[1-9][0-9]{0,2}$ ]] ||
    (( shard_index >= shard_count || shard_count > cells )); then
    printf 'Use 0 <= LADDER_SHARD_INDEX < LADDER_SHARD_COUNT <= panel cell count.\n' >&2
    exit 2
fi
printf 'GRID configurations_per_arm=24 copy_arms=7 extended_arms=8 sensitivity_arms=1 hint_branches=2 panel_cells=%s\n' "$cells"
"$ladder_python" --version
sha256sum -c gcp/code.sha256
(cd "$R1A_M10_INPUTS" && sha256sum -c "$root/gcp/m10_params.sha256")
(cd "$pytest_inputs" && sha256sum -c "$root/gcp/m10_params.sha256")
"$ladder_python" -m p3m.ladder_calibration > "$run_dir/calibration.csv" 2> "$run_dir/calibration.log"
head -n 1 "$run_dir/calibration.csv"
grep -F 'Figure 13' "$run_dir/calibration.csv"
R1A_M10_INPUTS="$pytest_inputs" "$ladder_python" -m pytest -q -p no:cacheprovider \
    --basetemp "$run_dir/pytest" tests
/usr/bin/time -v "$ladder_python" -u -m runs.ladder --mode "$mode" --workers "$workers" \
    "${panel_args[@]}" "${timing_args[@]}" --shard-index "$shard_index" --shard-count "$shard_count" --output "$run_dir/data"
cp gcp/code.sha256 gcp/m10_params.sha256 "$run_dir/"
{
    find "gcp/runs/$run_id/data" -type f -print0
    if [[ -d "$run_dir/timing_extra" ]]; then
        find "gcp/runs/$run_id/timing_extra" -type f -print0
    fi
    printf '%s\0' "gcp/runs/$run_id/"{calibration.csv,calibration.log,code.sha256,m10_params.sha256}
} | sort -z | xargs -0 sha256sum > "$run_dir/results.sha256"
sha256sum -c "$run_dir/results.sha256"
