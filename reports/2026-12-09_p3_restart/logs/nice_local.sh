#!/bin/bash
# Keep local compute of agent jobs at lowest priority on 4 of 10 cores (author's laptop is in use, 09/12).
while true; do
  for p in $(pgrep -f "M10_v23/.venv/bin/python3"); do
    renice -n 19 -p $p >/dev/null 2>&1; taskset -a -p -c 6-9 $p >/dev/null 2>&1
  done
  sleep 5
done
