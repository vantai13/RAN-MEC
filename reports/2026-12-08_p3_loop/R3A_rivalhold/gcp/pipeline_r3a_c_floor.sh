#!/bin/bash
# R3A-c rerun of cv 0.25 and 0.5 after DEVIATION 01 (factor floor 0.72), PREMISE_CARD_C.md (Claude, 09/12/2026).
# The first pipeline's parent (PID 2034) was killed so it does not power off; its cv 0 run (python PID 2049) continues.
set -u
ROOT=~/p3r2/reports/2026-12-08_p3_loop
R3=$ROOT/R3A_rivalhold
LOG=$R3/gcp/pipeline_r3a_c_floor.log
set -o noclobber; : > $LOG; set +o noclobber
echo "PIPELINE_START $(date -Is) nproc=$(nproc)" >> $LOG
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
export R1A_M10_INPUTS=~/p3r2/reports/2026-12-08_p3_math
P=$R1A_M10_INPUTS/M10_v23/.venv/bin/python3
cd $R3 && sha256sum -c --quiet $ROOT/logs/r3a_c_card_dev01.sha256 >> $LOG 2>&1; rc=$?; echo "CARD_DEV01_HASH_CHECK $rc" >> $LOG
if [ $rc != 0 ]; then echo "ABORT_HASH" >> $LOG; else
RAW=$(ls -d $R3/results/r3a_b_s*)
one() { cv=$1; cd $R3
  PYTHONPATH=$R3/code_c /usr/bin/time -v timeout 5400 $P analysis/premise_copy_cv.py $cv results/r3a_c/menu_cv${cv}_floor.jsonl 11 \
    results/r3a_b_methods_scored/claude_r3a_cells.csv $ROOT/R2A_coupling/results/claude_slot_methods_manifest_v2.jsonl $RAW \
    > logs/r3a_c_cv${cv}_floor.log 2>&1
  echo "R3A_C_FLOOR cv=$cv exit=$? $(date -Is)" >> $LOG; }
one 0.25 & one 0.5 &
wait
fi
while kill -0 2049 2>/dev/null; do sleep 20; done
echo "CV0_RUN_GONE $(date -Is)" >> $LOG
echo "PIPELINE_EXIT $(date -Is)" >> $LOG
sudo -n poweroff
