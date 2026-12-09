#!/bin/bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
sha256sum -c lock.sha256
if [[ "$1" == eval ]]; then
    sha256sum -c calibration.sha256
fi
python3 capture.py "$1" --workers 8
sha256sum -c lock.sha256
python3 score.py "$1"
if [[ "$1" == dev ]]; then
    sha256sum dev/{manifest.json,candidate_outcomes.json,decisions.json} > calibration.sha256
fi
