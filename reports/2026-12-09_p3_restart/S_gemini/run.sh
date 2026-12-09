#!/bin/bash
# Gemini survey with up to 3 attempts if agy fails fast (transient 404 seen 11:05). Keeps every attempt's output.
cd /home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/S_gemini
for a in 1 2 3; do
  s=$(date +%s)
  timeout 3600 agy -p "Follow the brief in /home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/S_gemini/BRIEF.md exactly. Do not write an implementation plan and do not narrate; do the survey and print the final Markdown document." --model gemini-4-neon-xhigh --settings "/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/S_gemini/settings.json" --print-timeout 3500s < /dev/null > attempt${a}_gemini_out.md 2> attempt${a}_gemini_err.log
  rc=$?; e=$(( $(date +%s) - s ))
  echo "attempt $a rc=$rc elapsed=${e}s $(date +%H:%M:%S)"
  if [ $rc -eq 0 ] && [ -s attempt${a}_gemini_out.md ]; then cp attempt${a}_gemini_out.md gemini_out.md; exit 0; fi
  [ $e -gt 300 ] && exit $rc
  sleep 20
done
