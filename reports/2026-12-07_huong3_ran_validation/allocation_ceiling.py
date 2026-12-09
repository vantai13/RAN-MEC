"""Diagnostic opportunity ceiling for choosing 64-byte allocations per episode."""

import json
import sys
from collections import Counter
from pathlib import Path

RUN = Path(__file__).resolve().parent.parent / "2026-12-07_huong3_long_paper"
OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(RUN))
from experiment_v2 import (  # noqa: E402
    HORIZON, SLOT, adaptive_stops, bin_values, decode_wire, encode_header,
    make_wire, misses_bound, raw_arrival_envelope, sha, shifted,
)


def main():
    source = RUN / "holdout.jsonl"
    assert sha(source) == (RUN / "holdout.sha256").read_text().split()[0]
    totals = {k: Counter() for k in ("hybrid", "bucket")}
    evaluations = []
    with source.open() as file:
        for raw in file:
            entry = json.loads(raw)
            case = entry["case"]
            safe = next(r["safe"] for r in entry["scores"] if r["deadline"] == 8)
            envelope = raw_arrival_envelope(case["cap"], case["rate"], case["burst"])
            decisions = {m: [] for m in totals}
            for k in (2, 3, 4):
                floor = case["floor"]
                cuts = adaptive_stops(floor, 6 - k, case["phase"], False, HORIZON)
                wire = make_wire(case, k, envelope)
                wire["ran"] = (encode_header(case, 0, 1) + b"".join(
                    SLOT.pack(*rec) for rec in bin_values(floor, cuts, False)
                )).hex()
                assert all((len(wire["ran"]) + len(wire["edge"][m])) // 2 == 64 for m in totals)
                capacity, matrices = decode_wire(case, wire)
                for method in totals:
                    bound = max(misses_bound(matrices[method], shifted(capacity, j), case["backlog"], 8)[0]
                                for j in range(-case["jitter"], case["jitter"] + 1))
                    decisions[method].append(int(bound * 20 <= case["floor_volume"]))
            for method, flags in decisions.items():
                assert safe or not any(flags)
                totals[method]["safe"] += safe
                for k, v in zip((2, 3, 4), flags):
                    totals[method][f"fixed_edge_{k}"] += v and safe
                totals[method]["union"] += any(flags) and safe
            evaluations.append({"id": case["id"], "safe": safe, "decisions": decisions})
    out = {"source_sha256": sha(source), "scope": "offline union after seeing decoded decisions; not deployable",
           "totals": totals, "rows": evaluations}
    with (OUT / "allocation_ceiling.json").open("x") as file:
        json.dump(out, file, indent=2)
        file.write("\n")
    print(json.dumps(totals, indent=2))


if __name__ == "__main__":
    main()
