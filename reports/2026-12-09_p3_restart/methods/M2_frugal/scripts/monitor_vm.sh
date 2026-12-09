#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
run_id=${1:?Specify the experiment run ID}
[[ $run_id =~ ^[a-zA-Z0-9_]+$ ]]
remote="p3methods/M2_FRUGAL/runs/$run_id"
out="results/gcp/$run_id"
mkdir -p "$out"
export RSYNC_RSH='ssh -o BatchMode=yes -o StrictHostKeyChecking=yes -o UpdateHostKeys=no'
while true; do
    if state=$(ssh -n -o BatchMode=yes -o StrictHostKeyChecking=yes -o UpdateHostKeys=no \
        dt4n-gcp2 "cd $remote && tail -n 4 pipeline.log"); then
        printf '%s\n%s\n' "$(date -Is)" "$state"
        if [[ $state == *'PIPELINE_EXIT '* ]]; then
            break
        fi
    else
        printf 'Polling failed at %s\n' "$(date -Is)"
    fi
    sleep 60
done
for try in 1 2 3; do
    if rsync -az --include='/pipeline.log' --include='/raw.sha256' --include='/raw/' \
        --include='/raw/*.jsonl.gz' --include='/timing/' --include='/replay/' \
        --include='/*/timing.csv' --exclude='*' "dt4n-gcp2:$remote/" "$out/"; then
        break
    fi
    [[ "$try" -lt 3 ]]
    sleep 15
done
if [[ $state == *'PIPELINE_EXIT rc=0 '* ]]; then
    (cd "$out" && sha256sum -c raw.sha256 > checksums.log)
else
    printf 'Remote process failed, see %s/pipeline.log\n' "$out" >&2
    exit 1
fi
