#!/usr/bin/env bash
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd)
scratch=$(mktemp -d -t ran-mec-recheck-XXXXXX)
trap 'rm -rf -- "$scratch"' EXIT
cp -R "$here/reports" "$here/paper" "$here/preceding_manuscripts" "$here/review_inputs" "$scratch/"
cd "$here"
sha256sum -c MANIFEST.sha256 > "$scratch/hashes.log"
printf 'Archived files match the manifest.\n'
export PYTHONDONTWRITEBYTECODE=1
py=${PYTHON:-python3}
rd="$scratch/reports"
prefix=2026-12-07_huong3_
(
 cd "$rd/${prefix}p4"
 rm audit.json
 "$py" audit_p4.py
 cmp audit.json "$here/reports/${prefix}p4/audit.json"
)
(
 cd "$rd/${prefix}p5"
 rm summary.json coverage.csv paired.csv families.csv
 "$py" score.py
 cmp summary.json "$here/reports/${prefix}p5/summary.json"
)
(
 cd "$rd/${prefix}p6"
 rm summary.json episodes.jsonl
 "$py" audit.py
 cmp summary.json "$here/reports/${prefix}p6/summary.json"
)
(
 cd "$rd/${prefix}p7_generalization"
 "$py" -m unittest -q test_p7
 rm audit.json
 "$py" audit.py
 cmp audit.json "$here/reports/${prefix}p7_generalization/audit.json"
)
"$py" "$scratch/paper/ledger/check_evidence.py" "$rd"
