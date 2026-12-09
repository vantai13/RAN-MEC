#!/bin/bash
# Launch round P3-math Codex jobs (08/12/2026). Usage: launch.sh JOB [timeout_s]
cd /home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math
CODEX=$(ls -d ~/.vscode-server/extensions/openai.chatgpt-*/bin/linux-x86_64/codex | tail -1)
J=$1; TO=${2:-7200}
n=$(ls logs/${J}*.log 2>/dev/null | wc -l)
[ -f logs/$J.log ] && mv logs/$J.log logs/${J}_run$n.log
setsid nohup timeout $TO $CODEX exec --ephemeral --skip-git-repo-check -s workspace-write -c sandbox_workspace_write.network_access=true --add-dir /home/vantai/papers/r2/p3math -C "$PWD" -o "$J/codex_last.md" "Follow the brief briefs/$J.md exactly (read briefs/COMMON.md and PROBLEM_v1.md first). If your output folder already has partial files from an earlier run, check them, reuse what is correct and continue. Final message in Vietnamese." < /dev/null > logs/$J.log 2>&1 &
echo "$J $! $(date +%H:%M:%S) timeout=$TO" >> logs/pids.txt
