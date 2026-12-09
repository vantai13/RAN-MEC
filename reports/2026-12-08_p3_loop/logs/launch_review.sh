#!/bin/bash
# launch_review.sh <JOB_ID> <JOB_DIR> [timeout_s]  -- Codex read-only reviewer
cd /home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop
CODEX=$(ls -d ~/.vscode-server/extensions/openai.chatgpt-*/bin/linux-x86_64/codex | tail -1)
J=$1; OUT=$2; TO=${3:-5400}
setsid nohup timeout $TO $CODEX exec --ephemeral --skip-git-repo-check -s read-only -C "$PWD" -o "$OUT/REVIEW_codex.md" "Follow briefs/R1_REVIEW.md for job $J (folder $OUT). Final message in Vietnamese." < /dev/null > logs/REV_$J.log 2>&1 &
echo "REV_$J $! $(date +%H:%M:%S) timeout=$TO out=$OUT/REVIEW_codex.md" >> logs/pids.txt
