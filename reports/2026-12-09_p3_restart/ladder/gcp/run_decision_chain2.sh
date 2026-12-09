#!/usr/bin/env bash
# Claude, 09/12/2026 12:4x local. Replaces run_decision_chain.sh after its timeout 18000 proved too short
# (30 workers on 16 physical cores, about 2x CPU-s per cell versus the 7-worker pilot).
# The main_carmap pipeline started by the first chain keeps running untouched (same single invocation).
# This script waits for it, then runs sensitivity once, then powers the VM off. No retry, no resume.
cd ~/p3restart/ladder || exit 2
log=gcp/runs/decision_v4_chain.log
main=gcp/runs/decision_v4_main_carmap
deadline=$(( $(date +%s) + 46800 ))   # overall safety cap 13 h from now
echo "CHAIN2_START $(date -Is) first chain and its timeout were stopped by Claude (timeout too short)" >> "$log"
until grep -q '^PIPELINE_EXIT ' "$main/pipeline.log"; do
  if [ "$(date +%s)" -ge "$deadline" ]; then echo "CHAIN2_CAP main not finished $(date -Is)" >> "$log"; sync; sudo -n poweroff; exit 4; fi
  sleep 60
done
echo "MAIN $(grep '^PIPELINE_EXIT ' "$main/pipeline.log") seen $(date -Is)" >> "$log"
if grep -q '^PIPELINE_EXIT rc=0 ' "$main/pipeline.log" && sha256sum -c --quiet "$main/results.sha256"; then
  left=$(( deadline - $(date +%s) ))
  LADDER_MODE=full LADDER_PANEL=sensitivity LADDER_WORKERS=30 LADDER_NO_POWEROFF=1 \
    LADDER_RUN_ID=decision_v4_sensitivity timeout "$left" bash gcp/pipeline_ladder.sh
  echo "SENS rc=$? $(date -Is)" >> "$log"
else
  echo "SENS skipped $(date -Is)" >> "$log"
fi
echo "CHAIN_END $(date -Is)" >> "$log"
sync
sudo -n poweroff
