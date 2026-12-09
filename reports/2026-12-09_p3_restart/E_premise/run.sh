#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python="$HOME/p3math/M10_v23/.venv/bin/python3"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
"$python" -V
"$python" -m unittest discover -s code -v
/usr/bin/time -v timeout 1150 "$python" -u code/run.py --workers 8 --output results
"$python" code/score.py results
cp code/config.json results/config.json
(cd results && sha256sum config.json raw.csv summary.csv gaps.csv verdict.json > SHA256SUMS)
