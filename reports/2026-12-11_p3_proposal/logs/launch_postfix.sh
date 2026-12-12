#!/bin/bash
# launch_postfix.sh <A_CoToken|B_SameCell|C_IndexShare> : Codex check of the v2 draft after Gemini's fix pass (12/12/2026)
D=/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_proposal; L=$1; W=/home/vantai/papers/r2/p3prop/W_$L
cp $D/briefs/C_postfix.md $W/review/BRIEF_POSTFIX.md
CODEX=$(ls -d ~/.vscode-server/extensions/openai.chatgpt-*/bin/linux-x86_64/codex | tail -1)
(cd $W; setsid nohup timeout 7200 $CODEX exec --ephemeral --skip-git-repo-check -s workspace-write -c sandbox_workspace_write.network_access=true -c 'service_tier="default"' $(cat $D/logs/mcp_approve_flags.txt) -C "$W" -o "$W/review/codex_postfix_last.md" "Read review/BRIEF_POSTFIX.md and follow it exactly. Work only inside this folder. Save review/POSTFIX.md incrementally. Do not call the claude CLI. Final message in Vietnamese, at most 8 lines." < /dev/null > $D/logs/PF_$L.log 2>&1 &)
sleep 8; P=$(ps -eo pid,args | grep "[c]odex exec --eph" | grep "BRIEF_POSTFIX" | grep -v "^ *[0-9]* timeout" | awk '{print $1}' | tail -1)
echo "postfix $L codex=$P $(date +%H:%M:%S)" | tee -a $D/logs/pids.txt
