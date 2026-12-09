#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
export R1A_M10_INPUTS="${R1A_M10_INPUTS:-$(realpath ../../..)/2026-12-08_p3_math}"
r1a_python="${R1A_PYTHON:-$R1A_M10_INPUTS/M10_v23/.venv/bin/python3}"
limit="$1"
shift
exec timeout "$limit" "$r1a_python" "$@"
