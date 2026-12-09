"""Score P7 decisions using only the audited raw panel."""
from __future__ import annotations

from collections import Counter
import csv
import json

from run import ALIGNMENTS, FACTORS, ROOT, digest, verify_lock


def decision(row):
    edge, ran = (row["splits"][key]["approve"] for key in ("edge", "ran"))
    return ("both" if ran else "edge_only") if edge else ("ran_only" if ran else "neither")


def sign_of_rank(row):
    e, r = (row["splits"][key]["bound"] for key in ("edge", "ran"))
    return "edge" if e < r else "ran" if r < e else "tie"


def group_result(group):
    safe = [row for row in group if row["safe"]]
    categories = {decision(row) for row in safe}
    rank = {sign_of_rank(row) for row in group}
    safe_rank = {sign_of_rank(row) for row in safe}
    return {
        "eligible": len(safe) >= 2,
        "reversal": {"edge_only", "ran_only"} <= categories,
        "rank_reversal": {"edge", "ran"} <= rank,
        "safe_rank_reversal": {"edge", "ran"} <= safe_rank,
    }


def count_groups(groups):
    outcomes = [group_result(g) for g in groups]
    return {"groups": len(groups), **{k: sum(o[k] for o in outcomes) for k in (
        "eligible", "reversal", "rank_reversal", "safe_rank_reversal"
    )}}


def count_cases(rows):
    status = Counter(decision(r) for r in rows if r["safe"])
    count = status.total()
    edge = status["both"] + status["edge_only"]
    ran = status["both"] + status["ran_only"]
    union = count - status["neither"]
    return {
        "rows": len(rows), "safe": count, "unsafe": len(rows) - count,
        "edge_only": status["edge_only"], "ran_only": status["ran_only"],
        "both": status["both"], "neither": status["neither"],
        "base_approvals": sum(r["safe"] and r["splits"]["base"]["approve"] for r in rows),
        "full_input_approvals": sum(r["safe"] and 20 * r["uncompressed"] <= r["n_min"] for r in rows),
        "edge_approvals": edge, "ran_approvals": ran, "union": union,
        "best_fixed": max(edge, ran), "gap": union - max(edge, ran),
        "false_approve_edge": sum(not r["safe"] and r["splits"]["edge"]["approve"] for r in rows),
        "false_approve_ran": sum(not r["safe"] and r["splits"]["ran"]["approve"] for r in rows),
        "edge_bound_win": sum(sign_of_rank(r) == "edge" for r in rows),
        "ran_bound_win": sum(sign_of_rank(r) == "ran" for r in rows),
        "bound_tie": sum(sign_of_rank(r) == "tie" for r in rows),
        **{f"{key}_bound_histogram": dict(sorted(Counter(r["splits"][key]["bound"] for r in rows).items()))
           for key in ("base", "edge", "ran")},
    }


def witness(row):
    return {
        "id": row["id"], "alignment_slots": row["alignment_slots"],
        "actual_misses": row["actual_misses"], "eligible": row["eligible"],
        "base_bound": row["splits"]["base"]["bound"],
        "edge_bound": row["splits"]["edge"]["bound"], "ran_bound": row["splits"]["ran"]["bound"],
    }


def save_csv(path, rows):
    with path.open("x", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=tuple(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main():
    verify_lock()
    raw = ROOT / "raw.jsonl"
    checksum = (ROOT / "raw.sha256").read_text().split()[0]
    assert digest(raw) == checksum
    rows = [json.loads(line) for line in raw.read_text(encoding="utf-8").splitlines()]
    audit = json.loads((ROOT / "audit.json").read_text())
    assert audit["rows"] == len(rows) == 4032
    groups = [rows[i:i + len(ALIGNMENTS)] for i in range(0, len(rows), len(ALIGNMENTS))]
    assert len(groups) == 576
    for index, group in enumerate(groups):
        assert tuple(r["alignment_slots"] for r in group) == ALIGNMENTS
        reference = group[0]
        for row in group:
            assert row["group"] == index
            assert all(row[k] == reference[k] for k in (*FACTORS, "floor", "actual_service", "eligible"))
    totals = count_cases(rows)
    assert totals["safe"] == audit["compliant"]
    assert totals["false_approve_ran"] == totals["false_approve_edge"] == 0
    group_totals = count_groups(groups)
    samples = []
    for group in groups:
        if group_result(group)["reversal"]:
            samples.append({"group": group[0]["group"],
                            **{f: group[0][f] for f in FACTORS},
                            "edge_only_witnesses": [witness(r) for r in group if r["safe"] and decision(r) == "edge_only"],
                            "ran_only_witnesses": [witness(r) for r in group if r["safe"] and decision(r) == "ran_only"]})
    strata = []
    for factor in FACTORS:
        for value in sorted({r[factor] for r in rows}):
            subset = [group for group in groups if group[0][factor] == value]
            strata.append({"axis": factor, "value": value, **count_groups(subset),
                           **count_cases([r for group in subset for r in group])})
    for b in sorted({r["burst_shape"] for r in rows}):
        for f in sorted({r["recovery_shape"] for r in rows}):
            subset = [group for group in groups if group[0]["burst_shape"] == b and group[0]["recovery_shape"] == f]
            strata.append({"axis": "shape_pair", "value": f"{b}/{f}", **count_groups(subset),
                           **count_cases([r for group in subset for r in group])})
    verdict = "NOT_EVALUABLE"
    if group_totals["eligible"]:
        verdict = "OBSERVED" if samples else "NOT_OBSERVED"
    result = {"verdict": verdict, "raw_sha256": checksum, **group_totals, **totals,
              "witness_groups": samples, "audit": audit}
    with (ROOT / "summary.json").open("x", encoding="utf-8") as output:
        json.dump(result, output, indent=2)
        output.write("\n")
    save_csv(ROOT / "strata.csv", strata)
    save_csv(ROOT / "alignments.csv",
             [{"alignment_slots": a, **count_cases([r for r in rows if r["alignment_slots"] == a])}
              for a in ALIGNMENTS])
    save_csv(ROOT / "groups.csv", [{"group": group[0]["group"], **{f: group[0][f] for f in FACTORS},
                                   **group_result(group), **count_cases(group)} for group in groups])
    output = result.copy()
    output.pop("witness_groups")
    print(json.dumps(output))


if __name__ == "__main__":
    main()
