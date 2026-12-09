#!/bin/bash
# Claude 09/12/2026: retrieve R3A raw outputs, verify checksums both sides, then launch R3A-b on the same VM.
set -eu
L=/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_loop
R=p3r2/reports/2026-12-08_p3_loop
gcloud compute instances start dt4n-research-01 --zone asia-southeast1-b >/dev/null 2>&1
for i in $(seq 1 30); do ssh -o ConnectTimeout=10 -o BatchMode=yes dt4n-gcp true 2>/dev/null && break; sleep 5; done
rsync -a dt4n-gcp:~/$R/R3A_rivalhold/results/ $L/R3A_rivalhold/results/
rsync -a dt4n-gcp:~/$R/R3A_rivalhold/logs/ $L/R3A_rivalhold/logs/
rsync -a dt4n-gcp:~/$R/R3A_rivalhold/gcp/pipeline_r3a.log $L/R3A_rivalhold/gcp/
remote=$(ssh dt4n-gcp "cd ~/$R/R3A_rivalhold && find results -path '*r3a_s*' -type f | sort | xargs sha256sum | sha256sum")
local=$(cd $L/R3A_rivalhold && find results -path '*r3a_s*' -type f | sort | xargs sha256sum | sha256sum)
echo "remote $remote"; echo "local  $local"
[ "$remote" = "$local" ] || { echo CHECKSUM_MISMATCH; exit 1; }
(cd $L/R3A_rivalhold && find results -path '*r3a_s*' -type f | sort | xargs sha256sum > $L/logs/r3a_raw_before_scoring.sha256)
rsync -a --exclude __pycache__ --exclude .pytest_cache $L/R3A_rivalhold/code_b $L/R3A_rivalhold/CARD_B.md $L/R3A_rivalhold/gcp dt4n-gcp:~/$R/R3A_rivalhold/
rsync -a $L/logs/r3a_b_code.sha256 $L/logs/r3a_card.sha256 dt4n-gcp:~/$R/logs/
ssh dt4n-gcp "cd ~/$R/R3A_rivalhold && sha256sum -c --quiet ../logs/r3a_b_code.sha256 && echo HASH_OK"
ssh -n -f dt4n-gcp "cd ~/$R/R3A_rivalhold && setsid nohup bash gcp/pipeline_r3a_b.sh > /dev/null 2>&1 < /dev/null &"
echo "R3A-b GCP $(date -Iseconds) pipeline_r3a_b.sh launched, same seeds 38200-38209, out R3A_rivalhold/results/r3a_b_sNN" >> $L/logs/pids.txt
echo LAUNCHED_B
