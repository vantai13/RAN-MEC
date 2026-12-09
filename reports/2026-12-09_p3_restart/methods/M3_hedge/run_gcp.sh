#!/usr/bin/env bash
# Run inside ~/p3methods/M3_HEDGE on dt4n-gcp2.
set -euo pipefail

run_id=${1:?Provide a new run ID}
[[ "$run_id" =~ ^[A-Za-z0-9_-]+$ ]]
run="runs/$run_id"
export R1A_M10_INPUTS="$HOME/p3math"
export PYTHONPATH="$PWD/code"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
m3_python="$R1A_M10_INPUTS/M10_v23/.venv/bin/python3"
mkdir -p runs
mkdir "$run"

exec > >(tee -a "$run/pipeline.log") 2>&1
trap 'status=$?; printf "PIPELINE_EXIT rc=%s %s\n" "$status" "$(date -Is)"' EXIT
printf "PIPELINE_START %s\n" "$(date -Is)"

sha256sum --strict -c config/m3_code.sha256
(cd "$R1A_M10_INPUTS" && sha256sum --strict -c "$OLDPWD/config/m10_params.sha256")
"$m3_python" -B -m pytest -q -p no:cacheprovider tests/test_hedge.py

manifest="results/explore_manifest.json"
timeout 4h bash -e -c '
    "$1" -B -m runs.hedge_replay "$2" "$3" --workers 14 --phase timing
    "$1" -B -m runs.hedge_replay "$2" "$3" --workers 14 --phase remaining
' _ "$m3_python" "$manifest" "$run/data"
(
    cd "$run"
    find data/raw -type f -name '*.jsonl.gz' -print0 | sort -z | xargs -0 sha256sum > raw.sha256
    sha256sum --strict -c raw.sha256
)
"$m3_python" -B -m runs.hedge_score "$run/data/raw" "$run/scores" --set explore
