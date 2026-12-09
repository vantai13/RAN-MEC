#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
run_id=${1:?Specify a fresh run ID}
[[ $run_id =~ ^[a-zA-Z0-9_]+$ ]]
instance=$(curl -fsS --max-time 5 -H 'Metadata-Flavor: Google' http://metadata.google.internal/computeMetadata/v1/instance/name)
[[ $instance = dt4n-research-02 ]]
run="$PWD/runs/$run_id"
mkdir -p "$PWD/runs"
mkdir "$run"
exec > "$run/pipeline.log" 2>&1
trap 'status=$?; printf "PIPELINE_EXIT rc=%s at=%s\n" "$status" "$(date -Is)"' EXIT
printf 'PIPELINE_START at=%s\n' "$(date -Is)"
start=$SECONDS
export R1A_M10_INPUTS="$HOME/p3math" PYTHONPATH="$PWD/code"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
py="$R1A_M10_INPUTS/M10_v23/.venv/bin/python3"
test -x "$py"
sha256sum -c --quiet config/source.sha256
(cd "$R1A_M10_INPUTS" && sha256sum -c "$OLDPWD/scripts/m10_params.sha256")
"$py" -B -m pytest -q -p no:cacheprovider --basetemp "$run/pytest" tests/test_frugal.py

timing=(
    main_carmap54_uma_v60_f90_d20_x10_b1_h100_driving
    main_sim100_uma_v3_f90_d15_x10_b1_h100_misc
    radio_stress_carmap54_uma_v60_f90_d20_x20_b1_h100_driving
)
timeout 4200 "$py" -B -m runs.frugal_run run --design config/design.json \
    --cells "${timing[@]}" --workers 3 --output "$run/timing"

remaining=$((14400 - (SECONDS - start)))
mapfile -t cells < <("$py" -B - "$run/timing/timing.csv" "$remaining" "${timing[@]}" <<'PY'
import csv
import json
from math import ceil
from pathlib import Path
import sys

csv_path, remaining, *timed = sys.argv[1:]
rows = list(csv.DictReader(Path(csv_path).open()))
todo = [row["cell"] for row in json.loads(Path("config/design.json").read_text())["rows"]
        if row["cell"] not in timed]
worst = max(float(row["wall_s"]) for row in rows)
projected = worst * ceil(len(todo) / 14) * 1.5
print(f"PROJECTION cells={len(todo)} workers=14 worst_timing_wall_s={worst:.3f} "
      f"conservative_wall_s={projected:.3f} remaining_s={remaining}", file=sys.stderr)
if projected >= int(remaining):
    sys.exit("Projected wall exceeds remaining brief budget")
print(*todo, sep="\n")
PY
)
test "${#cells[@]}" = 37
timeout "$remaining" "$py" -B -m runs.frugal_run run --design config/design.json \
    --cells "${cells[@]}" --workers 14 --output "$run/replay"
mkdir "$run/raw"
cp "$run"/{timing,replay}/raw/*.jsonl.gz "$run/raw/"
test "$(find "$run/raw" -maxdepth 1 -name '*.jsonl.gz' | wc -l)" = 40
(cd "$run" && sha256sum raw/*.jsonl.gz > raw.sha256 && sha256sum -c --quiet raw.sha256)
