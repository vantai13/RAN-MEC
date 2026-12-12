#!/bin/bash
# wait_any.sh PID... : wait until the first of the PIDs exits, print which
while true; do for p in "$@"; do if ! kill -0 $p 2>/dev/null; then echo "EXITED $p $(date +%H:%M:%S)"; exit 0; fi; done; sleep 20; done
