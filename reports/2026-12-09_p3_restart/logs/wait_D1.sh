#!/bin/bash
for p in 53080 53183; do while kill -0 $p 2>/dev/null; do sleep 30; done; echo "pid $p done $(date +%H:%M:%S)"; done
