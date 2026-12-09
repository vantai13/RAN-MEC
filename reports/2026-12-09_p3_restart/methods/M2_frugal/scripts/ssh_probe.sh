#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")/.."
for ordinal in $(seq 0 8); do
    printf 'attempt=%s at=%s\n' "$ordinal" "$(date -Is)"
    if ssh -n -o BatchMode=yes -o ConnectTimeout=10 dt4n-gcp2 true; then
        printf 'reachable at=%s\n' "$(date -Is)"
        exit 0
    fi
    if (( ordinal < 8 )); then
        sleep 300
    fi
done
printf 'unreachable at=%s\n' "$(date -Is)"
exit 1
