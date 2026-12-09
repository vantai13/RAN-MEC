#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
export R1A_M10_INPUTS="${R1A_M10_INPUTS:-$(realpath ../../../2026-12-08_p3_math)}"
export PYTHONPATH="$PWD/code" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
py="$R1A_M10_INPUTS/M10_v23/.venv/bin/python3"
run_id=${1:?Specify the GCP run ID}
[[ $run_id =~ ^[a-zA-Z0-9_]+$ ]]
run="results/gcp/$run_id"
saved="../../ladder/pilot_v5b/replay/raw"
(cd "$run" && sha256sum -c --quiet raw.sha256)
nice -n 10 "$py" -B - "$run/raw" <<'PY'
import json
from pathlib import Path
import sys

design = json.loads(Path("config/design.json").read_text())
expected = {row["cell"] + ".jsonl.gz" for row in design["rows"]}
observed = {p.name for p in Path(sys.argv[1]).glob("*.jsonl.gz")}
if expected != observed:
    raise ValueError((sorted(expected - observed), sorted(observed - expected)))
print(f"Manifest matches {len(expected)} raw files")
PY
nice -n 10 "$py" -B scripts/check_common_train.py "$saved" "$run/raw"
nice -n 10 "$py" -B -m runs.frugal_score "$run/raw" results/gcp_train --split train
m2_penalty=$(nice -n 10 "$py" -B -c 'import json; print(json.load(open("results/gcp_train/audit.json"))["freeze_from_train"]["penalty"])')
printf 'M2 penalty chosen only from training = %s\n' "$m2_penalty"
nice -n 10 "$py" -B -m runs.frugal_score "$run/raw" results/explore --split explore --frozen-lambda "$m2_penalty"
nice -n 10 "$py" -B scripts/report_stats.py results/explore --penalty "$m2_penalty"
nice -n 10 "$py" -B scripts/variant_log.py results/v2_saved_pilot LOG.md --explore results/explore
