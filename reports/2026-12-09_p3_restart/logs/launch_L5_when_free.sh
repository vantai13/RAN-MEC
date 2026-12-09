#!/bin/bash
# Launch L5_RESYNC when any of E_PREMISE (74599), L_FIX (78677), S_BASE (78681) exits. Cap 3 Codex jobs.
R=/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart
while kill -0 74599 2>/dev/null && kill -0 78677 2>/dev/null && kill -0 78681 2>/dev/null; do sleep 20; done
cd $R/ladder_l5
timeout 7200 /home/vantai/.vscode-server/extensions/openai.chatgpt-26.1201.41126-linux-x64/bin/linux-x86_64/codex exec --ephemeral --skip-git-repo-check -s workspace-write -c sandbox_workspace_write.network_access=true -c 'service_tier="priority"' -C $R/ladder_l5 -o codex_last.md "Follow the brief $R/briefs/L5_RESYNC.md exactly. Final message in Vietnamese." < /dev/null > $R/logs/L5_RESYNC.log 2>&1 &
P=$!
echo "L5_RESYNC fast PID $P $(date +%H:%M:%S) timeout=7200" >> $R/logs/pids.txt
echo "L5_RESYNC launched PID $P $(date +%H:%M:%S)"
wait $P
echo "L5_RESYNC done $(date +%H:%M:%S)"
