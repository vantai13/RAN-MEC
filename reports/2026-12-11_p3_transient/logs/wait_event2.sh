#!/bin/bash
# Exit when a READY_GCP / DONE_GCP file appears (not yet handled) or a watched PID exits.
D=/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_transient
PIDS="$*"
while true; do
  for L in T0 T1 K2 P1 R9; do
    [ -f $D/$L/READY_GCP ] && [ ! -f $D/$L/GCP_UP ] && { echo "EVENT READY_GCP $L $(date +%H:%M:%S)"; cat $D/$L/READY_GCP; exit 0; }
    [ -f $D/$L/DONE_GCP ] && [ ! -f $D/$L/.done_seen ] && { echo "EVENT DONE_GCP $L $(date +%H:%M:%S)"; exit 0; }
  done
  for p in $PIDS; do kill -0 $p 2>/dev/null || { echo "EVENT EXIT pid=$p $(date +%H:%M:%S)"; exit 0; }; done
  sleep 30
done
