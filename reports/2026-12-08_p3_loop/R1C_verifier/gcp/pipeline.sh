#!/bin/bash
# R1C premise screen on GCP (Claude, 08/12/2026). One design per process, all slices in parallel.
set -u
cd ~/p3loop/R1C_verifier/code
LOG=../logs/gcp_pipeline.log
set -o noclobber; : > $LOG; set +o noclobber
echo "PIPELINE_START $(date -Is) nproc=$(nproc)" >> $LOG
export P3M_REFERENCE_WORKSPACE=~/p3loop/ref PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
sha256sum ~/p3loop/ref/M2_params/params.yaml ~/p3loop/ref/M4_mech/mech.yaml ~/p3loop/ref/M10_v23/screen/production_manifest_6.jsonl >> $LOG
P=../gcp-venv/bin/python
if [ ! -x $P ]; then /home/ubuntu/.local/share/uv/python/cpython-3.14.5-linux-x86_64-gnu/bin/python3.14 -m venv ../gcp-venv && ../gcp-venv/bin/python -m pip -q install -r requirements.txt >> $LOG 2>&1; fi
$P -c "import numpy, scipy, sys; print('py', sys.version.split()[0], 'numpy', numpy.__version__, 'scipy', scipy.__version__)" >> $LOG
timeout 600 $P -m pytest -q -p no:cacheprovider tests/test_verifier_premise.py tests/test_verifiers.py >> $LOG 2>&1; echo "PYTEST_EXIT $?" >> $LOG
tasks=../gcp/tasks.txt; : > $tasks
for i in 2 3; do echo "reduced $i" >> $tasks; done
for i in $(seq 0 15); do echo "stress $i" >> $tasks; done
for i in $(seq 0 7); do echo "deadline $i" >> $tasks; done
for i in $(seq 0 11); do echo "core $i" >> $tasks; done
run_one() { m=$1; i=$2; out=../results/gcp_${m}_$(printf %02d $i)
  /usr/bin/time -v timeout 7200 $P -m runs.verifier_premise $m --workers 1 --design-offset $i --design-count 1 --out $out > ../logs/gcp_${m}_$(printf %02d $i).log 2>&1
  echo "TASK $m $i exit=$? $(date -Is)" >> $LOG; }
export -f run_one; export P LOG
xargs -P 31 -L 1 bash -c 'run_one $0 $1' < $tasks
echo "PIPELINE_EXIT $(date -Is)" >> $LOG
sudo -n poweroff
