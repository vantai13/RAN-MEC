#!/bin/bash
# Launch E_PREMISE when V_BASE (66571) or R_RESYNC (66572) exits, keeping at most 3 Codex jobs.
R=/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart
while kill -0 66571 2>/dev/null && kill -0 66572 2>/dev/null; do sleep 20; done
cd $R/E_premise
timeout 5400 /home/vantai/.vscode-server/extensions/openai.chatgpt-26.1201.41126-linux-x64/bin/linux-x86_64/codex exec --ephemeral --skip-git-repo-check -s workspace-write -c sandbox_workspace_write.network_access=true -c 'service_tier="priority"' -C $R/E_premise -o codex_last.md "Follow the brief $R/briefs/E_PREMISE.md exactly. Final message in Vietnamese." < /dev/null > $R/logs/E_PREMISE.log 2>&1 &
echo "E_PREMISE fast PID $! $(date +%H:%M:%S) timeout=5400" >> $R/logs/pids.txt
echo "E_PREMISE launched PID $! $(date +%H:%M:%S)"
wait
echo "E_PREMISE done $(date +%H:%M:%S)"
