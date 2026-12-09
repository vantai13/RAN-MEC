#!/usr/bin/env bash
# Recheck archived P6 without modifying the ZIP, the original research directory, or saved outcomes.
set -euo pipefail
if [[ $# -ne 2 ]]; then
    echo 'usage: reproduce_archive.sh ARCHIVE.zip NEW_OUTPUT_DIRECTORY' >&2
    exit 2
fi
archive="$(realpath "$1")"
script_root="$(cd "$(dirname "$0")" && pwd)"
mkdir "$2"
output="$(realpath "$2")"
stage="$(mktemp -d)"
trap 'rm -rf "$stage"' EXIT
sha256sum "$archive" > "$output/archive.sha256"
unzip -tq "$archive" > "$output/archive_zip.log"
unzip -q "$archive" -d "$stage"
cd "$stage/RAN_MEC_v05_reproduction"
sha256sum -c MANIFEST.sha256 > "$output/archive_manifest.log"
p6="$PWD/reports/2026-12-07_huong3_p6"
cd "$p6"
sha256sum -c audit.sha256 > "$output/original_scorers.log"
sha256sum -c check_native.sha256 >> "$output/original_scorers.log"
sha256sum -c diagnose_mapping.sha256 >> "$output/original_scorers.log"
sha256sum -c outputs.sha256 > "$output/archived_outputs.log"
mkdir "$output/archived" "$output/reproduced"
for name in episodes.jsonl summary.json mapping_diagnostic.json; do
    mv "$name" "$output/archived/$name"
done
python3 -B audit.py > "$output/audit.log" 2>&1
python3 -B check_native.py > "$output/independent_check.json" 2> "$output/independent_check.stderr"
python3 -B diagnose_mapping.py > "$output/diagnose_mapping.log" 2>&1
for name in episodes.jsonl summary.json mapping_diagnostic.json; do
    cmp "$name" "$output/archived/$name"
    mv "$name" "$output/reproduced/$name"
done
(cd "$output/reproduced" && sha256sum -c <(awk '$2 != "manifest.json" {print}' "$p6/outputs.sha256")) \
    > "$output/reproduced_outputs.log"
python3 -B "$script_root/audit_boundary.py" --p6 "$p6" \
    --output "$output/boundary_checks.json" > "$output/boundary_checks.log" 2>&1
echo 'Archived P6 and independent boundary checks matched.'
