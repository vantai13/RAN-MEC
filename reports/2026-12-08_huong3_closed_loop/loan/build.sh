#!/bin/bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
ns3_cut=/home/vantai/research/simulators/ns-3-dev
headers=(-I"$ns3_cut/build/include" -I"$ns3_cut/src/lte/model")
lib=(-L"$ns3_cut/build/lib" -Wl,-rpath,"$ns3_cut/build/lib")
compile=(g++ -std=c++23 -O2 -fPIC "${headers[@]}")
pids=()
for file in lte-enb-phy lte-ue-phy rr-ff-mac-scheduler; do
    "${compile[@]}" -c "$file.cc" -o "$file.o" > "$file.build.log" 2>&1 &
    pids+=("$!")
done
for pid in "${pids[@]}"; do wait "$pid"; done
g++ -shared -o partial.so lte-enb-phy.o lte-ue-phy.o rr-ff-mac-scheduler.o \
  "${lib[@]}" -lns3.47-lte-default -lns3.47-core-default
"${compile[@]}" native.cc -o native "${lib[@]}" \
  -lns3.47-lte-default -lns3.47-point-to-point-default -lns3.47-applications-default \
  -lns3.47-internet-default -lns3.47-mobility-default -lns3.47-network-default -lns3.47-core-default -ldl
