#!/bin/bash
# launch.sh <LANE> [timeout_s] : one Codex audit lane (11/12/2026)
D=/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_audit; cd $D
CODEX=$(ls -d ~/.vscode-server/extensions/openai.chatgpt-*/bin/linux-x86_64/codex | tail -1)
J=$1; TO=${2:-18000}; B=$(ls briefs/${J}_*.md | grep -v -E "\.v[0-9]+_" | head -1)
setsid nohup timeout $TO $CODEX exec --ephemeral --skip-git-repo-check -s workspace-write -c sandbox_workspace_write.network_access=true -c 'service_tier="default"' --add-dir /home/vantai/papers/r2/p3audit -C "$D" -o "$D/$J/codex_last.md" "Follow the brief $B exactly (read briefs/COMMON.md first). Do not call the claude CLI. If $J/CLAUDE_NOTE.md exists, read it first and follow it. If your folders already have partial files, check them, reuse what is correct and continue. Final message in Vietnamese." < /dev/null > logs/$J.log 2>&1 &
echo "$J $! $(date +%H:%M:%S) timeout=$TO brief=$B" >> logs/pids.txt
