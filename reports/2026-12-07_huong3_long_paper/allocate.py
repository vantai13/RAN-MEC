"""Try asymmetric byte allocations on discovery data, then carry frozen settings forward."""

import json
import sys
from collections import Counter

from experiment_v2 import (
    ENCODERS, HERE, HORIZON, SLOT, adaptive_stops, bin_values, decode_wire, encode_header,
    make_wire, misses_bound, raw_arrival_envelope, sha, shifted, write_new,
)


def run(split):
    suffix = "explore_v2" if split == "explore" else "holdout"
    raw = HERE / f"{suffix}.jsonl"
    assert sha(raw) == raw.with_suffix(".sha256").read_text().split()[0]
    if split == "holdout":
        lock = json.loads((HERE / "holdout.lock.json").read_text())
        assert all(sha(HERE / path) == digest for path, digest in lock.items())
        selected = json.loads((HERE / "selection.json").read_text())
        allocations = {method: (selected[method],) for method in ENCODERS}
    else:
        allocations = dict.fromkeys(ENCODERS, (2, 3, 4))
    totals = {(method, k): Counter() for method, values in allocations.items() for k in values}
    rows = []
    with raw.open(encoding="utf-8") as file:
        for line in file:
            entry = json.loads(line)
            case = entry["case"]
            truth = next(row for row in entry["scores"] if row["deadline"] == 8)
            envelope = raw_arrival_envelope(case["cap"], case["rate"], case["burst"])
            for k in sorted(set().union(*allocations.values())):
                chosen = tuple(method for method, values in allocations.items() if k in values)
                wire = make_wire(case, k, envelope)
                floor = case["floor"]
                radio_stops = adaptive_stops(floor, 6 - k, case["phase"], False, HORIZON)
                radio = encode_header(case, 0, 1) + b"".join(
                    SLOT.pack(*item) for item in bin_values(floor, radio_stops, False)
                )
                wire["ran"] = radio.hex()
                srv, matrices = decode_wire(case, wire)
                capacity = [shifted(srv, delta) for delta in range(-case["jitter"], case["jitter"] + 1)]
                for method in chosen:
                    wire_size = (len(wire["edge"][method]) + len(wire["ran"])) // 2
                    assert wire_size == 64
                    bound = max(misses_bound(matrices[method], s, case["backlog"], 8)[0] for s in capacity)
                    assert bound >= truth["truth_miss"]
                    approve = int(20 * bound <= truth["floor_volume"])
                    item = totals[method, k]
                    item["safe"] += truth["safe"]
                    item["unsafe"] += 1 - truth["safe"]
                    item["true_approve"] += approve * truth["safe"]
                    item["false_approve"] += approve * (1 - truth["safe"])
                    rows.append({
                        "id": case["id"], "family": case["family"], "method": method, "edge_records": k,
                        "ran_records": 6 - k, "bytes": wire_size, "bound_miss": bound,
                        "safe": truth["safe"], "approve": approve,
                    })
    write_new(HERE / f"{split}_allocation.jsonl", "".join(json.dumps(r) + "\n" for r in rows))
    data = [{"method": method, "edge_records": k, "ran_records": 6 - k, **metrics}
            for (method, k), metrics in totals.items()]
    write_new(HERE / f"{split}_allocation.json", json.dumps(data, indent=2) + "\n")
    for row in data:
        print(row["method"], row["edge_records"], row["ran_records"], row["true_approve"], row["false_approve"])


if __name__ == "__main__":
    run(sys.argv[1])
