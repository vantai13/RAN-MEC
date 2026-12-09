#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
export P3M_WORKSPACE="${P3M_WORKSPACE:-$(realpath ../../../2026-12-08_p3_math)}"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python_bin="${R1B_PYTHON:-$P3M_WORKSPACE/M10_v23/.venv/bin/python3}"
limit="$1"
shift
exec timeout "$limit" /usr/bin/time -v "$python_bin" "$@"
