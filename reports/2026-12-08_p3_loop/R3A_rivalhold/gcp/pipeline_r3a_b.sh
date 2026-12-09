#!/bin/bash
# R3A-b fair static hold baselines (CARD_B.md), one run on fresh test seeds 38200-38209 (Claude, 09/12/2026, Codex out of credits).
# Card ../CARD.md and code hashes ../../logs/r3a_card.sha256, ../../logs/r3a_b_code.sha256 written before this run.
set -u
ROOT=~/p3r2/reports/2026-12-08_p3_loop
R3=$ROOT/R3A_rivalhold
LOG=$R3/gcp/pipeline_r3a_b.log
set -o noclobber; : > $LOG; set +o noclobber
echo "PIPELINE_START $(date -Is) nproc=$(nproc)" >> $LOG
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
export R1A_M10_INPUTS=~/p3r2/reports/2026-12-08_p3_math
P=$R1A_M10_INPUTS/M10_v23/.venv/bin/python3
cd $R3 && sha256sum -c --quiet $ROOT/logs/r3a_b_code.sha256 >> $LOG 2>&1; echo "CODE_HASH_CHECK $?" >> $LOG
sha256sum $R1A_M10_INPUTS/M2_params/params.yaml $R1A_M10_INPUTS/M4_mech/mech.yaml $ROOT/R2A_coupling/results/claude_slot_methods_manifest_v2.jsonl >> $LOG
cd $R3/code_b && timeout 900 $P -m pytest -q -p no:cacheprovider tests/test_r3a_b.py tests/test_r3a.py tests/test_r2a.py tests/test_r2a_scores.py >> $LOG 2>&1; rc=$?; echo "PYTEST_EXIT $rc" >> $LOG
if [ $rc != 0 ]; then echo "ABORT_TESTS $(date -Is)" >> $LOG; sudo -n poweroff; exit 1; fi
shard() { i=$1; cd $R3/code_b
  /usr/bin/time -v timeout 10800 $P -m runs.r2a slot ../results/r3a_b_s$(printf %02d $i) --manifest $ROOT/R2A_coupling/results/claude_slot_methods_manifest_v2.jsonl --shards 11 --shard $i --workers 3 --methods --frontier --radio-reference --oracle-step 8 --oracle-max-extra 8 --test-base 38200 > ../logs/r3a_b_s$(printf %02d $i).log 2>&1
  echo "R3A_SHARD $i exit=$? $(date -Is)" >> $LOG; }
for i in $(seq 0 10); do shard $i & done
wait
echo "R3A_ALL_DONE $(date -Is)" >> $LOG
echo "PIPELINE_EXIT $(date -Is)" >> $LOG
sudo -n poweroff
