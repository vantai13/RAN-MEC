#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
old=../2026-12-08_huong3_ack_cutover
(cd "$old" && sha256sum -c truth.sha256)
(cd /home/vantai/brainstorm_idea-h3-paper/long_system_v07 && sha256sum -c ARTIFACTS.sha256)
python3 score.py --legacy "$old/truth_epa" "$old/truth_eva"
