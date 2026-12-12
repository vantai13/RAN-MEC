#!/bin/bash
# Relaunch D3b and D3c after the Codex account switch (11/12/2026). Each reads its CLAUDE_NOTE.md first.
D=/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_discovery; cd $D
CODEX=$(ls -d ~/.vscode-server/extensions/openai.chatgpt-*/bin/linux-x86_64/codex | tail -1)
for J in D3c; do  # D3b is only frozen (SIGSTOP 40472): resume with kill -CONT 40472; relaunch with its CLAUDE_NOTE only if it then fails
  B=$(ls briefs/${J}_*.md); [ "$J" = D3b ] && X="briefs/COMMON.md and briefs/D3_model.md" || X="briefs/COMMON.md, briefs/D3_model.md and R3/REVIEW.md"
  mv -n logs/$J.log logs/$J.run1.log 2>/dev/null
  setsid nohup timeout 18000 $CODEX exec --ephemeral --skip-git-repo-check -s workspace-write -c sandbox_workspace_write.network_access=true -c 'service_tier="default"' --add-dir /home/vantai/papers/r2/p3disc -C "$D" -o "$D/$J/codex_last.md" "Read $J/CLAUDE_NOTE.md first and follow it. Then follow the brief $B exactly (read $X first). Do not call the claude CLI. Final message in Vietnamese." < /dev/null > logs/$J.log 2>&1 &
  echo "$J-run2 $! $(date +%H:%M:%S) relaunch after account switch brief=$B" >> logs/pids.txt
done
tail -2 logs/pids.txt
