#!/bin/bash
# Full E3 screening on n2-highcpu-32 (P3-math round, 08/12/2026). Written by Claude from M10_v23/screen/RUNPLAN.md.
cd ~/p3math/M10_v23 || exit 1
LOG=~/p3math/pipeline_m10.log
set -o noclobber
exec > "$LOG" 2>&1
echo "PIPELINE_START $(date -Is) host=$(hostname) nproc=$(nproc)"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
rc=0
.venv/bin/python3 -B -m pytest -q -p no:cacheprovider screen || rc=$?
echo "PYTEST_EXIT rc=$rc $(date -Is)"
if [ "$rc" -eq 0 ]; then
  seeds=6
  out="screen/production_m10/s${seeds}"
  mkdir -p "$out/raw" "$out/logs"
  run_logs=$(mktemp -d "$PWD/$out/logs/run.XXXXXX")
  .venv/bin/python3 -B screen/screen.py manifest --seeds "$seeds" > "$out/manifest.jsonl" || rc=$?
  cmp screen/production_manifest_6.jsonl "$out/manifest.jsonl" || { echo MANIFEST_MISMATCH; rc=9; }
  [ "$rc" -eq 0 ] || { echo "PIPELINE_EXIT rc=$rc $(date -Is)"; sudo -n poweroff; exit $rc; }
  echo "RUN_START $(date -Is)"
  seq 0 7 | timeout 14400 xargs -n 1 -P 8 bash -c '
    set -euo pipefail
    /usr/bin/time -v .venv/bin/python3 -B screen/screen.py run --seeds "$1" \
      --shards 8 --shard "$4" --workers 4 --out "$2/raw/shard-$4" > "$3/shard-$4.log" 2>&1
  ' _ "$seeds" "$out" "$run_logs" || rc=$?
  echo "RUN_EXIT rc=$rc $(date -Is)"
  for s in own_summary.py aggregate.py m8_diagnostics.py; do
    /usr/bin/time -v .venv/bin/python3 -B screen/$s --raw "$out/raw" --manifest "$out/manifest.jsonl" --out "$out" > "$run_logs/${s%.py}.log" 2>&1 || { r=$?; echo "AGG_FAIL $s rc=$r"; rc=$((rc==0 ? r : rc)); }
  done
  ( cd "$out" && find raw -type f | sort | xargs sha256sum | sha256sum ) > ~/p3math/raw_checksum_m10.txt
fi
echo "PIPELINE_EXIT rc=$rc $(date -Is)"
sudo -n poweroff
