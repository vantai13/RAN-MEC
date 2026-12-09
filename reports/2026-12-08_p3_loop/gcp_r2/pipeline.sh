#!/bin/bash
# Round 2 takeover run on GCP (Claude, 09/12/2026, Codex out of credits).
# R2A: slot methods incl. B3S (Ngo-style sync) on all 316 attainable balanced cells, 11 shards x 3 workers.
# R2C: method-local train then test, 3 workers, same commands as the dead Codex job.
set -u
ROOT=~/p3r2/reports/2026-12-08_p3_loop
LOG=$ROOT/gcp_r2/pipeline.log
set -o noclobber; : > $LOG; set +o noclobber
echo "PIPELINE_START $(date -Is) nproc=$(nproc)" >> $LOG
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
VENV=~/p3r2/reports/2026-12-08_p3_math/M10_v23/.venv
if [ ! -x $VENV/bin/python3 ]; then
  /home/ubuntu/.local/share/uv/python/cpython-3.14.5-linux-x86_64-gnu/bin/python3.14 -m venv $VENV && $VENV/bin/python3 -m pip -q install -r $ROOT/R2A_coupling/code/requirements.txt >> $LOG 2>&1
fi
P=$VENV/bin/python3
$P -c "import numpy, scipy, sys; print('py', sys.version.split()[0], 'numpy', numpy.__version__, 'scipy', scipy.__version__)" >> $LOG
sha256sum ~/p3r2/reports/2026-12-08_p3_math/M2_params/params.yaml ~/p3r2/reports/2026-12-08_p3_math/M4_mech/mech.yaml $ROOT/R2A_coupling/results/claude_slot_methods_manifest_v2.jsonl >> $LOG
cd $ROOT/R2A_coupling/code && timeout 600 $P -m pytest -q -p no:cacheprovider tests/test_r2a.py tests/test_r2a_scores.py >> $LOG 2>&1; echo "PYTEST_R2A_EXIT $?" >> $LOG
cd $ROOT/R2C_codec/code && timeout 600 $P -m pytest -q -p no:cacheprovider tests/test_r2c.py >> $LOG 2>&1; echo "PYTEST_R2C_EXIT $?" >> $LOG
r2a_shard() { i=$1; cd $ROOT/R2A_coupling/code
  /usr/bin/time -v timeout 10800 $P -m runs.r2a slot ../results/claude_gcp_methods_s$(printf %02d $i) --manifest ../results/claude_slot_methods_manifest_v2.jsonl --shards 11 --shard $i --workers 3 --methods --frontier --radio-reference --oracle-step 8 --oracle-max-extra 8 > ../logs/claude_gcp_methods_s$(printf %02d $i).log 2>&1
  echo "R2A_SHARD $i exit=$? $(date -Is)" >> $LOG; }
r2c_chain() { cd $ROOT/R2C_codec/code
  /usr/bin/time -v timeout 10800 $P -m runs.r2c method-train --design method-local --workers 3 --weight-file ../results/weight_v2.csv --out ../results/method_train_v3c.csv > ../results/method_train_v3c.log 2>&1
  echo "R2C_TRAIN exit=$? $(date -Is)" >> $LOG
  /usr/bin/time -v timeout 10800 $P -m runs.r2c method-test --design method-local --workers 3 --weight-file ../results/weight_v2.csv --premise-train ../results/premise_train_v3.csv --premise-test ../results/premise_test_v3.csv --method-train ../results/method_train_v3c.csv --out ../results/method_test_v3c.csv > ../results/method_test_v3c.log 2>&1
  echo "R2C_TEST exit=$? $(date -Is)" >> $LOG; }
export -f r2a_shard r2c_chain; export P LOG ROOT
for i in $(seq 0 10); do r2a_shard $i & done
r2c_chain &
wait
echo "PIPELINE_EXIT $(date -Is)" >> $LOG
sudo -n poweroff
