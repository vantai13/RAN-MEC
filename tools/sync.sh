#!/usr/bin/env bash
# Copy code, reports and summary tables of the RAN-MEC work into this repo.
# Raw run outputs, third-party sources, paper PDFs and caches stay in the local workspace.
set -euo pipefail
repo=$(cd "$(dirname "$0")/.." && pwd)
cd "$repo"
src=$HOME/brainstorm_idea/r2/reports
folders="INDEX.md 2026-12-07_R2_combination_RQs.md 2026-12-07_single_rq 2026-12-07_6g_edge_extensions"
folders="$folders $(cd "$src" && ls -d 2026-12-07_huong3_* 2026-12-08_huong3_*)"
folders="$folders 2026-12-08_ranmec_lever 2026-12-08_p3_math 2026-12-08_p3_loop 2026-12-09_p3_restart 2026-12-09_sys_rules 2026-12-10_problem_review 2026-12-10_gate0 2026-12-10_rediscovery 2026-12-11_p3_discovery 2026-12-11_p3_e2 2026-12-11_p3_transient 2026-12-11_p3_audit 2026-12-11_p3_survey 2026-12-11_p3_proposal"
mkdir -p reports paper_v07
tmp=$(mktemp -d)
for r in code data; do sed "s#EXCLUDE_RULES#$repo/tools/exclude.rules#" "$repo/tools/$r.rules" > "$tmp/$r.rules"; done
(cd "$src" && rsync -a --prune-empty-dirs --max-size=5m --filter="merge $tmp/code.rules" $folders "$repo/reports/")
(cd "$src" && rsync -a --prune-empty-dirs --max-size=2m --filter="merge $tmp/data.rules" $folders "$repo/reports/")
rsync -a --prune-empty-dirs --max-size=5m --exclude=.git/ --exclude=build/ --exclude=__pycache__/ --exclude='*.pyc' \
  "$HOME/brainstorm_idea-h3-paper/" "$repo/paper_v07/"
# Redact the VM address (read from the local ssh config, never stored here) and institutional e-mails.
vm_ip=$(ssh -G dt4n-gcp 2>/dev/null | awk '/^hostname /{print $2}')
if [[ "$vm_ip" =~ ^[0-9.]+$ ]]; then
  grep -rlI --exclude-dir=.git -F "$vm_ip" reports paper_v07 | xargs -r sed -i "s/${vm_ip//./\\.}/<VM_IP>/g" || true
fi
grep -rlI --exclude-dir=.git -E '@(gm\.)?uit\.edu\.vn' reports paper_v07 | xargs -r sed -i -E 's/[A-Za-z0-9._%+-]+@(gm\.)?uit\.edu\.vn/email-redacted/g' || true
rm -rf "$tmp"
