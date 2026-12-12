#!/bin/bash
# wait_any.sh PID... : exits when the first of the given PIDs ends; prints which
while true; do for p in "$@"; do if ! kill -0 $p 2>/dev/null; then echo "EXITED $p $(date +%H:%M:%S)"; exit 0; fi; done; sleep 30; done
