#!/bin/bash
# Relaunch round-1 Codex jobs after usage-limit reset (13:58 on 08/12/2026). Continue from partial files.
cd /home/vantai/brainstorm_idea/r2/reports/2026-12-08_ranmec_lever
CODEX=$(ls -d ~/.vscode-server/extensions/openai.chatgpt-*/bin/linux-x86_64/codex | tail -1)
for J in "$@"; do
  n=$(ls logs/${J}*.log 2>/dev/null | wc -l)
  [ -f logs/$J.log ] && mv logs/$J.log logs/${J}_run$n.log
  setsid nohup timeout 7200 $CODEX exec --ephemeral --skip-git-repo-check -s workspace-write -c sandbox_workspace_write.network_access=true --add-dir /home/vantai/papers/r2/ranmec -C "$PWD" -o "$J/codex_last.md" "Follow the brief briefs/$J.md exactly (read briefs/COMMON.md first). Earlier runs of this brief were stopped (service-tier change, then a usage limit), not because of an error. Your output folder already contains partial files, and Claude may have added files under $J/claude/ (read them, do not modify them). Check what exists, reuse what is correct, continue from there, and finish the report. Final message in Vietnamese." < /dev/null > logs/$J.log 2>&1 &
  echo "$J $! $(date +%H:%M)" >> logs/pids_relaunch.txt
done
