#!/bin/bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
ns3_sys5=/home/vantai/research/simulators/ns-3-dev
g++ -std=c++23 -O2 -fPIC -I"$ns3_sys5/build/include" -I"$ns3_sys5/src/lte/model" \
  native/native.cc -o native/native -L"$ns3_sys5/build/lib" -Wl,-rpath,"$ns3_sys5/build/lib" \
  -lns3.47-lte-default -lns3.47-point-to-point-default -lns3.47-applications-default \
  -lns3.47-internet-default -lns3.47-mobility-default -lns3.47-network-default -lns3.47-core-default -ldl
