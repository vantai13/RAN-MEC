#!/bin/bash
# Run after the author switches the Codex account (credits ran out 15:31 on 08/12/2026).
# Order: M4 (sources) and RV_M1 (review) first, M5 after both finish (it reads their outputs).
cd /home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math
CODEX=$(ls -d ~/.vscode-server/extensions/openai.chatgpt-*/bin/linux-x86_64/codex | tail -1)
logs/launch.sh M4_mech 5400
n=$(ls logs/RV_M1*.log 2>/dev/null | wc -l); mv logs/RV_M1.log logs/RV_M1_run$n.log
setsid nohup timeout 5400 $CODEX exec --ephemeral --skip-git-repo-check -s read-only -C "$PWD" -o RV_M1/codex_last.md "Follow the brief briefs/RV_M1.md exactly. You are read-only. An earlier run stopped because the account ran out of credits. Final message in Vietnamese." < /dev/null > logs/RV_M1.log 2>&1 &
echo "RV_M1 $! $(date +%H:%M:%S) relaunch read-only" >> logs/pids.txt
