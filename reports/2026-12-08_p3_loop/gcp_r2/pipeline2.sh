#!/bin/bash
# Round 2 takeover run, attempt 2 for R2A (Claude, 09/12/2026).
# Attempt 1 (pipeline.sh) did not export R1A_M10_INPUTS, so R2A read no params.yaml
# (KeyError 'regimes', 11/11 shards exit 1 in seconds; logs kept as claude_gcp_methods_sNN).
# The R2C chain of attempt 1 (subshell PID passed as $1) keeps running; this script waits for it, then powers off.
set -u
ROOT=~/p3r2/reports/2026-12-08_p3_loop
LOG=$ROOT/gcp_r2/pipeline2.log
R2C_PID=${1:-0}
set -o noclobber; : > $LOG; set +o noclobber
echo "PIPELINE2_START $(date -Is) nproc=$(nproc) r2c_pid=$R2C_PID" >> $LOG
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
export R1A_M10_INPUTS=~/p3r2/reports/2026-12-08_p3_math
P=$R1A_M10_INPUTS/M10_v23/.venv/bin/python3
sha256sum $R1A_M10_INPUTS/M2_params/params.yaml $R1A_M10_INPUTS/M4_mech/mech.yaml $ROOT/R2A_coupling/results/claude_slot_methods_manifest_v2.jsonl >> $LOG
cd $ROOT/R2A_coupling/code && timeout 600 $P -m pytest -q -p no:cacheprovider tests/test_r2a.py tests/test_r2a_scores.py >> $LOG 2>&1; echo "PYTEST_R2A_EXIT $?" >> $LOG
r2a_shard() { i=$1; cd $ROOT/R2A_coupling/code
  /usr/bin/time -v timeout 10800 $P -m runs.r2a slot ../results/claude_gcp2_methods_s$(printf %02d $i) --manifest ../results/claude_slot_methods_manifest_v2.jsonl --shards 11 --shard $i --workers 3 --methods --frontier --radio-reference --oracle-step 8 --oracle-max-extra 8 > ../logs/claude_gcp2_methods_s$(printf %02d $i).log 2>&1
  echo "R2A_SHARD $i exit=$? $(date -Is)" >> $LOG; }
for i in $(seq 0 10); do r2a_shard $i & done
wait
echo "R2A_ALL_DONE $(date -Is)" >> $LOG
while [ "$R2C_PID" != 0 ] && kill -0 $R2C_PID 2>/dev/null; do sleep 30; done
echo "R2C_CHAIN_GONE $(date -Is)" >> $LOG
echo "PIPELINE2_EXIT $(date -Is)" >> $LOG
sudo -n poweroff
