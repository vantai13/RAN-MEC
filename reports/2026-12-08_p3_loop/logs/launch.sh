#!/bin/bash
# Launch Paper 3 method-loop Codex jobs (08/12/2026). Usage: launch.sh JOB OUTDIR [timeout_s]
cd /home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop
CODEX=$(ls -d ~/.vscode-server/extensions/openai.chatgpt-*/bin/linux-x86_64/codex | tail -1)
J=$1; OUT=$2; TO=${3:-10800}
mkdir -p "$OUT"
n=$(ls logs/${J}*.log 2>/dev/null | wc -l)
[ -f logs/$J.log ] && mv logs/$J.log logs/${J}_run$n.log
setsid nohup timeout $TO $CODEX exec --ephemeral --skip-git-repo-check -s workspace-write -c sandbox_workspace_write.network_access=true --add-dir /home/vantai/papers/r2/p3loop -C "$PWD" -o "$OUT/codex_last.md" "Follow the brief briefs/$J.md exactly (read briefs/COMMON.md first). If your output folder already has partial files from an earlier run, check them, reuse what is correct and continue. Final message in Vietnamese." < /dev/null > logs/$J.log 2>&1 &
echo "$J $! $(date +%H:%M:%S) timeout=$TO out=$OUT" >> logs/pids.txt
