#!/bin/bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
ns3_dir=${NS3_DIR:-/home/vantai/research/simulators/ns-3-dev}
lib_dir="$ns3_dir/build/lib"
g++ -std=c++23 -O2 -Wall -Wextra -Wno-unused-parameter \
  -I"$ns3_dir/build/include" queue_audit.cc -o queue_audit \
  -L"$lib_dir" -Wl,-rpath,"$lib_dir" \
  -lns3.47-lte-default -lns3.47-point-to-point-default -lns3.47-applications-default \
  -lns3.47-internet-default -lns3.47-mobility-default -lns3.47-network-default -lns3.47-core-default
