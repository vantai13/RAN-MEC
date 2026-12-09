#!/usr/bin/env python3
"""Read the exact local ns-3 LTE AMC byte sizes used by the SYS1 feasibility note."""

import argparse
import json
import re
from pathlib import Path


def parse_downlink_tables(path: Path) -> tuple[list[int], list[list[int]]]:
    source = re.sub(r"/\*.*?\*/|//[^\n]*", "", path.read_text(), flags=re.S)
    mcs_match = re.search(r"McsToItbsDl\[29\]\s*=\s*\{([^}]+)\}", source)
    tbs_match = re.search(r"TransportBlockSizeTable\[110\]\[27\]\s*=\s*\{(.*?)\};", source, re.S)
    if mcs_match is None or tbs_match is None:
        raise ValueError("Unsupported ns-3 LTE AMC table layout")
    mapping = list(map(int, re.findall(r"\d+", mcs_match[1])))
    table = [
        list(map(int, re.findall(r"\d+", row)))
        for row in re.findall(r"\{([^}]+)\}", tbs_match[1])
    ]
    if len(mapping) != 29 or len(table) != 110 or any(len(row) != 27 for row in table):
        raise ValueError("Unexpected ns-3 LTE AMC table dimensions")
    return mapping, table


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ns3-dir", required=True, type=Path)
    args = parser.parse_args()
    mapping, table = parse_downlink_tables(args.ns3_dir / "src/lte/model/lte-amc.cc")
    sizes = [2, 4, 8, 12, 24]
    threshold = 530 + 2  # P6 known SDU bytes and single-SDU fixed UM header.
    result = {}
    for prbs in sizes:
        by_mcs = [table[prbs - 1][itbs] // 8 for itbs in mapping]
        eligible = [(mcs, size) for mcs, size in enumerate(by_mcs) if size >= threshold]
        result[prbs] = {
            "first_mcs_with_enough_rlc_budget": eligible[0][0] if eligible else None,
            "rlc_budget_bytes_at_first_mcs": eligible[0][1] if eligible else None,
            "tbs_bytes_at_mcs_0": by_mcs[0],
            "validity": "single layer, single active LC, no extra bytes charged outside modeled RLC budget",
        }
    print(json.dumps({"threshold_bytes": threshold, "cases_by_prb": result}, indent=2))


if __name__ == "__main__":
    main()
