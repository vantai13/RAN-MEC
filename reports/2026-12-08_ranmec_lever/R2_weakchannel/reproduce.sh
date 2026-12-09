#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"
r2_python=${R2_PYTHON:-.venv/bin/python3}
"$r2_python" -B code/test_nr.py > nr_tests.log 2>&1
"$r2_python" -B code/test_replay.py > replay_tests.log 2>&1
"$r2_python" -B code/screen.py > channel_screen.log 2>&1
if "$r2_python" -B code/experiment.py preflight > preflight.log 2>&1; then
    echo "Full input preflight PASS"
else
    grep -q 'ValueError: Full test input coverage' preflight.log || {
        cat preflight.log
        exit 1
    }
    tail -1 preflight.log
fi
/usr/bin/time -f 'wall_s=%e user_s=%U sys_s=%S max_rss_kb=%M exit=%x' \
    "$r2_python" -B code/experiment.py pilot > pilot.log 2>&1
"$r2_python" -B code/audit_results.py > audit.log 2>&1
/usr/bin/time -f 'wall_s=%e user_s=%U sys_s=%S max_rss_kb=%M exit=%x' \
    "$r2_python" -B code/benchmark.py > benchmark.log 2>&1
"$r2_python" -B -c 'import numpy, scipy, pyarrow; print(numpy.__version__, scipy.__version__, pyarrow.__version__)' > versions.log
cat channel_screen.log audit.log
