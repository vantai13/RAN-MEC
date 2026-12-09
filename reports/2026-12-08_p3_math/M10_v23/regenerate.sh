#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
output_dir="${1:-results/regenerated}"
mkdir -p "$output_dir"
if [[ ! -x .venv/bin/python3 ]]; then
    python3 -m venv .venv
    .venv/bin/python3 -m pip install -r requirements.txt
fi
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
py=.venv/bin/python3
"$py" -m pytest -q -p no:cacheprovider 2>&1 | tee "$output_dir/pytest.log"
"$py" ../../2026-12-08_ranmec_lever/R2_weakchannel/code/test_nr.py > "$output_dir/nr_r2.log" 2>&1
timeout 1190 "$py" -m runs.experiments E1 --workers 3 --folder "$output_dir" 2>&1 | tee "$output_dir/E1.log"
timeout 1190 "$py" -m runs.experiments E2 --workers 6 --folder "$output_dir" 2>&1 | tee "$output_dir/E2.log"
timeout 1190 "$py" -m runs.e3 pilot --workers 4 --out "$output_dir/e3_pilot" 2>&1 | tee "$output_dir/E3_pilot.log"
"$py" -m runs.report --folder "$output_dir"
