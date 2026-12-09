#!/usr/bin/env bash
# Claude, 09/12/2026. Decision run v5 on the L_FIX4B code (manifest gcp/code.sha256 = 83c2b608...).
# One invocation per panel: main_carmap, then sensitivity if main exits rc=0 with a valid checksum.
# Caps are about 2x the 30-worker projection (main 4.697 h, sensitivity 6.544 h, RUN_PLAN.md).
# No retry, no resume. The VM powers itself off at the end.
cd ~/p3restart/ladder || exit 2
log=gcp/runs/decision_v5_chain.log
main=gcp/runs/decision_v5_main_carmap
start=$(date +%s)
deadline=$(( start + 72000 ))   # overall cap 20 h
echo "CHAIN3_START $(date -Is) manifest=$(sha256sum gcp/code.sha256 | cut -c1-16)" >> "$log"
LADDER_MODE=full LADDER_PANEL=main_carmap LADDER_WORKERS=30 LADDER_NO_POWEROFF=1 \
  LADDER_RUN_ID=decision_v5_main_carmap timeout 34000 bash gcp/pipeline_ladder.sh
echo "MAIN rc=$? $(date -Is)" >> "$log"
if grep -q '^PIPELINE_EXIT rc=0 ' "$main/pipeline.log" && sha256sum -c --quiet "$main/results.sha256"; then
  left=$(( deadline - $(date +%s) ))
  [ "$left" -gt 47000 ] && left=47000
  LADDER_MODE=full LADDER_PANEL=sensitivity LADDER_WORKERS=30 LADDER_NO_POWEROFF=1 \
    LADDER_RUN_ID=decision_v5_sensitivity timeout "$left" bash gcp/pipeline_ladder.sh
  echo "SENS rc=$? cap=$left $(date -Is)" >> "$log"
else
  echo "SENS skipped $(date -Is)" >> "$log"
fi
echo "CHAIN_END $(date -Is)" >> "$log"
sync
sudo -n poweroff
