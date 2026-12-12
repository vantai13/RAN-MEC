#!/bin/bash
# launch_final.sh <LANE> : Codex final check after round 2 (12/12/2026)
D=/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_proposal; L=$1; W=/home/vantai/papers/r2/p3prop/W_$L
cp $D/briefs/C_final.md $W/review/BRIEF_FINAL.md
CODEX=$(ls -d ~/.vscode-server/extensions/openai.chatgpt-*/bin/linux-x86_64/codex | tail -1)
(cd $W; setsid nohup timeout 5400 $CODEX exec --ephemeral --skip-git-repo-check -s workspace-write -c 'service_tier="default"' -C "$W" -o "$W/review/codex_final_last.md" "Read review/BRIEF_FINAL.md and follow it exactly. Work only inside this folder. Do not call the claude CLI. Final message in Vietnamese, at most 6 lines." < /dev/null > $D/logs/FC_$L.log 2>&1 &)
sleep 8; P=$(ps -eo pid,args | grep "[c]odex exec --eph" | grep "BRIEF_FINAL" | grep -v "^ *[0-9]* timeout" | awk '{print $1}' | tail -1)
echo "final $L codex=$P $(date +%H:%M:%S)" | tee -a $D/logs/pids.txt
