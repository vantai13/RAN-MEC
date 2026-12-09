#!/bin/bash
# Claude 09/12: launch the three method jobs (cap 3 Codex), default tier, 4 h each.
R=/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart
CODEX=$(ls -d ~/.vscode-server/extensions/openai.chatgpt-*/bin/linux-x86_64/codex | tail -1)
for J in M1_SELECT:M1_select M2_FRUGAL:M2_frugal M3_HEDGE:M3_hedge; do
  JOB=${J%%:*}; DIR=$R/methods/${J##*:}
  cd $DIR
  timeout 14400 $CODEX exec --ephemeral --skip-git-repo-check -s workspace-write \
    -c sandbox_workspace_write.network_access=true -c 'service_tier="default"' -C $DIR -o codex_last.md \
    "Follow the brief $R/briefs/$JOB.md exactly (it starts by pointing to $R/briefs/M_COMMON.md). Final message in Vietnamese." \
    < /dev/null > $R/logs/$JOB.log 2>&1 &
  echo "$JOB default-tier PID $! $(date +%H:%M:%S) timeout=14400" >> $R/logs/pids.txt
done
