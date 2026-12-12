#!/bin/bash
# Relaunch transient-round Codex lanes that stopped on "out of credits" (11/12/2026). Each reads its CLAUDE_NOTE.md first.
D=/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_transient; cd $D
for J in "$@"; do
  mv -n logs/$J.log logs/$J.run$(date +%H%M).log 2>/dev/null
  bash logs/launch.sh $J
done
tail -n $# logs/pids.txt
