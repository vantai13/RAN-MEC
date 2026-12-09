"""Post-run diagnostics on the saved panel. The primary verdict is unchanged."""
import csv
from collections import Counter
import json

from run import HEADER, HORIZON, SLOT, T, ROOT, digest, unpack_profile
from score import decision, group_result


def decoded(row, mode, domain):
    contract = bytes.fromhex(row["splits"][mode][f"{domain}_wire"])
    start = HEADER.size + (SLOT.size if domain == "edge" else 0)
    return unpack_profile(contract[start:], T if domain == "edge" else HORIZON)


def diagnostics(rows):
    groups = [rows[i:i + 7] for i in range(0, len(rows), 7)]
    ranks = [g for g in groups if group_result(g)["safe_rank_reversal"]]
    by_recovery = {}
    for shape in sorted({r["recovery_shape"] for r in rows}):
        selected = [r for r in rows if r["recovery_shape"] == shape]
        safe = [r for r in selected if r["safe"]]
        counts = Counter(decision(r) for r in safe)
        delta_by_slot = [tuple(new - old for new, old in zip(decoded(r, "ran", "ran"),
                                                           decoded(r, "edge", "ran"), strict=True))
                         for r in selected]
        by_recovery[shape] = {
            "compliant": len(safe), "edge_only": counts["edge_only"], "ran_only": counts["ran_only"],
            "both": counts["both"], "neither": counts["neither"],
            "total_ran_floor_change": dict(Counter(sum(delta) for delta in delta_by_slot)),
            "ran_profiles_identical": sum(not any(delta) for delta in delta_by_slot),
            "ran_profiles_have_local_loss": sum(min(delta) < 0 for delta in delta_by_slot),
        }
    modes = ("edge_only", "ran_only")
    paired = {
        mode: sorted({r["group"] for r in rows if r["safe"] and decision(r) == mode}) for mode in modes
    }
    assert not (set(paired["edge_only"]) & set(paired["ran_only"]))
    return {
        "exclusive_groups": {mode: len(ids) for mode, ids in paired.items()},
        "by_recovery": by_recovery,
        "three_compliant_rank_reversals": [
            [{"id": r["id"], "group": r["group"], "shift_ms": r["alignment_slots"], "compliant": r["safe"],
              "miss": r["actual_misses"], "n": r["eligible"],
              "edge_bound": r["splits"]["edge"]["bound"], "ran_bound": r["splits"]["ran"]["bound"],
              "decision": decision(r)} for r in g]
            for g in ranks
        ],
    }


def main():
    path = ROOT / "raw.jsonl"
    assert digest(path) == (ROOT / "raw.sha256").read_text().split()[0]
    rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]
    table = diagnostics(rows)
    with (ROOT / "diagnostic.json").open("x", encoding="utf-8") as output:
        json.dump(table, output, indent=2)
        output.write("\n")
    with (ROOT / "recovery_diagnostics.csv").open("x", encoding="utf-8", newline="") as output:
        keys = next(iter(table["by_recovery"].values())).keys()
        writer = csv.DictWriter(output, fieldnames=["recovery", *keys])
        writer.writeheader()
        writer.writerows({"recovery": shape, **metrics} for shape, metrics in table["by_recovery"].items())
    print(json.dumps({k: v for k, v in table.items() if k != "three_compliant_rank_reversals"}))


if __name__ == "__main__":
    main()
