#!/bin/bash
# launch_review.sh <A_CoToken|B_SameCell|C_IndexShare> : Codex read-only check + Gemini critique of one thuyết minh (12/12/2026)
set -e
D=/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_proposal; L=$1
W=/home/vantai/papers/r2/p3prop/W_$L; G=/home/vantai/papers/r2/p3prop/G_${L}_ws
test -s $W/out/THUYET_MINH.md
mkdir -p $W/review $G/out $G/inputs
sha256sum $W/out/THUYET_MINH.md > $W/review/THUYET_MINH.sha256
cp $D/briefs/R_codex_check.md $W/review/BRIEF_CHECK.md
CODEX=$(ls -d ~/.vscode-server/extensions/openai.chatgpt-*/bin/linux-x86_64/codex | tail -1)
(cd $W; setsid nohup timeout 7200 $CODEX exec --ephemeral --skip-git-repo-check -s workspace-write -c sandbox_workspace_write.network_access=true -c 'service_tier="default"' $(cat $D/logs/mcp_approve_flags.txt) -C "$W" -o "$W/review/codex_last.md" "Read review/BRIEF_CHECK.md and follow it exactly. Read only files inside this folder and public web pages. Write only inside review/. Never modify out/THUYET_MINH.md. Save review/CHECK.md incrementally. Do not call the claude CLI. Final message in Vietnamese, at most 8 lines." < /dev/null > $D/logs/RC_$L.log 2>&1 &)
cp $W/out/THUYET_MINH.md $G/; cp -r $W/dossier $G/; cp $W/SELECTION.md $W/W_OUTLINE.md $W/RULE_3C.md $G/
cp $W/inputs/PRIOR_EVIDENCE.md $W/inputs/SYSTEM_CHECKS.md $G/inputs/; cp $D/briefs/R_gemini_critique.md $G/BRIEF.md
(cd $G && HOME=${AGY_HOME:-$HOME} setsid nohup timeout 3600 /home/vantai/.local/bin/agy -p "Read BRIEF.md in this folder and follow it exactly. Read only files inside this folder and public pages for identifiers listed in dossier/refs.csv; run no code; write no files except out/CRITIQUE_draft.md. Print your full critique as Markdown." --model gemini-4-neon-xhigh --dangerously-skip-permissions --sandbox --print-timeout 3600s < /dev/null > $G/out/CRITIQUE.md 2> $G/out/stderr.log &)
sleep 5
echo "review $L $(date +%H:%M:%S): $(pgrep -f "codex exec.*W_$L" | head -1) codex / $(pgrep -f "agy -p.*" -n) agy" >> $D/logs/pids.txt
tail -1 $D/logs/pids.txt
