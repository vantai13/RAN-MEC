#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
output_dir="${1:-results/reproduction}"
report_file="${2:-$output_dir/REPORT.md}"
mkdir -p "$output_dir"
if [[ ! -x .venv/bin/python3 ]]; then
    python3 -m venv .venv
    .venv/bin/python3 -m pip install -r requirements.txt
fi
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
py=.venv/bin/python3
"$py" -m pytest -q -p no:cacheprovider | tee "$output_dir/pytest.log"
"$py" ../../2026-12-08_ranmec_lever/R2_weakchannel/code/test_nr.py > "$output_dir/nr_r2.log" 2>&1
timeout 1200 "$py" -m runs.experiments E1 --workers 4 --folder "$output_dir" > "$output_dir/E1.log" 2>&1
timeout 1200 "$py" -m runs.experiments E2 --workers 4 --folder "$output_dir" > "$output_dir/E2.log" 2>&1
timeout 1200 "$py" -m runs.benchmark --folder "$output_dir" > "$output_dir/benchmark.log" 2>&1
"$py" -m runs.report --folder "$output_dir" --report "$report_file"
