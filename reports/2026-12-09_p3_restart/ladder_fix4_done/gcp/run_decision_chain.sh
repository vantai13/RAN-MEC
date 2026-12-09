#!/usr/bin/env bash
# Claude, 09/12/2026: decision run as two panels in RUN_PLAN.md order, then power the VM off.
# Test seeds 88000-88019 run once. No retry, no resume.
cd ~/p3restart/ladder || exit 2
log=gcp/runs/decision_v4_chain.log
[ -e "$log" ] && exit 3
echo "CHAIN_START $(date -Is)" > "$log"
LADDER_MODE=full LADDER_PANEL=main_carmap LADDER_WORKERS=30 LADDER_NO_POWEROFF=1 \
  LADDER_RUN_ID=decision_v4_main_carmap timeout 18000 bash gcp/pipeline_ladder.sh
rc=$?
echo "MAIN rc=$rc $(date -Is)" >> "$log"
if [ "$rc" -eq 0 ] && grep -q '^PIPELINE_EXIT rc=0 ' gcp/runs/decision_v4_main_carmap/pipeline.log \
   && sha256sum -c --quiet gcp/runs/decision_v4_main_carmap/results.sha256; then
  LADDER_MODE=full LADDER_PANEL=sensitivity LADDER_WORKERS=30 LADDER_NO_POWEROFF=1 \
    LADDER_RUN_ID=decision_v4_sensitivity timeout 25200 bash gcp/pipeline_ladder.sh
  echo "SENS rc=$? $(date -Is)" >> "$log"
else
  echo "SENS skipped $(date -Is)" >> "$log"
fi
echo "CHAIN_END $(date -Is)" >> "$log"
sync
sudo -n poweroff
