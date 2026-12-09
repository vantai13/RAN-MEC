"""Post-hoc source attribution on already recorded envelopes and decisions."""

import csv
import json
from collections import Counter

from pilot import HERE, RAW, approve, cohort_misses, decode, digest, load_json, shifted, verify_lock


def replay(case, edge_method, radio_method, limit):
    upper = decode(case["messages"][edge_method][0], case, 0)
    lower = decode(case["messages"][radio_method][1], case, 1)
    misses = max(
        cohort_misses(upper, shifted(lower, shift), case["backlog"], case["scored"], case["deadline"])
        for shift in range(-case["jitter"], case["jitter"] + 1)
    )
    wire_bytes = (len(case["messages"][edge_method][0]) + len(case["messages"][radio_method][1])) // 2
    return approve(misses, case["min_volume"], limit), wire_bytes


def main():
    verify_lock()
    if (HERE / "raw.sha256").read_text().split()[0] != digest(HERE / RAW):
        raise ValueError("Raw checksum mismatch")
    limit = load_json("config.json")["max_loss_fraction"]
    combos = {
        "phase_both": ("phase", "phase"),
        "adaptive_edge_only": ("adaptive", "phase"),
        "adaptive_ran_only": ("phase", "adaptive"),
        "adaptive_both": ("adaptive", "adaptive"),
    }
    counts = {}
    example = None
    with (HERE / RAW).open() as rf, (HERE / "decisions.csv").open(newline="") as df:
        for line, row in zip(rf, csv.DictReader(df), strict=True):
            case = json.loads(line)
            assert case["id"] == int(row["id"])
            good = int(row["safe"])
            results = {name: replay(case, *methods, limit) for name, methods in combos.items()}
            assert all(size == 64 for _, size in results.values())
            assert results["phase_both"][0] == bool(int(row["phase_approve"]))
            assert results["adaptive_both"][0] == bool(int(row["adaptive_approve"]))
            for name, (accepted, _) in results.items():
                for factor in ("all", case["family"]):
                    metric = counts.setdefault(factor, {}).setdefault(name, Counter())
                    metric["safe"] += good
                    metric["unsafe"] += 1 - good
                    metric["true_approvals"] += good * accepted
                    metric["false_approvals"] += (1 - good) * accepted
            if example is None and good and results["adaptive_both"][0] and not results["phase_both"][0]:
                example = {
                    "id": case["id"], "family": case["family"], "clock_jitter_slots": case["jitter"],
                    "truth_misses": int(row["misses"]), "truth_volume": int(row["volume"]),
                    "min_volume": case["min_volume"],
                    "phase_bound_misses": int(row["phase_bound"]),
                    "adaptive_bound_misses": int(row["adaptive_bound"]),
                }
    with (HERE / "diagnostic.json").open("x", encoding="utf-8") as file:
        json.dump({"scope": "post-hoc; same raw data", "counts": counts, "first_rescued_case": example}, file, indent=2)
        file.write("\n")
    print(json.dumps({"all": counts["all"], "example": example}, indent=2))


if __name__ == "__main__":
    main()
