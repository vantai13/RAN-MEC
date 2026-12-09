#!/usr/bin/env bash
# Doan Van Tai. GCP pilot from the L5_RESYNC brief, 09/12/2026.
set -euo pipefail

cd "$(dirname "${BASH_SOURCE[0]}")"
root="$PWD"
export R1A_M10_INPUTS="$HOME/p3math" PYTHONPATH="$root/code"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
resync_python="$R1A_M10_INPUTS/M10_v23/.venv/bin/python3"
mkdir pilot
exec > pilot/pipeline.log 2>&1
trap 'status=$?; printf "PIPELINE_EXIT rc=%s %s\n" "$status" "$(date -Is)"' EXIT

printf 'PIPELINE_START %s host=%s vCPU=%s workers=7\n' "$(date -Is)" "$(hostname)" "$(nproc --all)"
"$resync_python" -c 'import sys,numpy,scipy; print(sys.version,numpy.__version__,scipy.__version__)'
sha256sum -c --quiet source.sha256
sha256sum -c --quiet baseline_v1.sha256
sha256sum -c --quiet fixtures.sha256
(cd "$R1A_M10_INPUTS" && sha256sum -c --quiet "$root/m10_params.sha256")
cmp "$R1A_M10_INPUTS/M2_params/params.yaml" "$root/fixtures/2026-12-08_p3_math/M2_params/params.yaml"
cmp "$R1A_M10_INPUTS/M4_mech/mech.yaml" "$root/fixtures/2026-12-08_p3_math/M4_mech/mech.yaml"
R1A_M10_INPUTS="$root/fixtures/2026-12-08_p3_math" "$resync_python" -m pytest -q -p no:cacheprovider --basetemp "$root/pilot/pytest" tests > pilot/tests.log 2>&1
/usr/bin/time -v "$resync_python" -u -m runs.ladder --mode pilot --workers 7 --output pilot/replay > pilot/replay.log 2>&1
"$resync_python" -m runs.ladder_rescore pilot/replay pilot/rescored > pilot/rescore.log
for file in summary_main.csv summary_sensitivity.csv headroom_main.csv headroom_sensitivity.csv; do
    cmp "pilot/replay/$file" "pilot/rescored/$file"
done
"$resync_python" -m runs.ladder_pilot_ledger pilot/replay --summaries pilot/rescored > pilot/aggregate.json
printf 'RESULTS_READY %s\n' "$(date -Is)"
