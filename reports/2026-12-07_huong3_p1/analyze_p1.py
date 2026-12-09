"""Score the saved panel and independently check exact oracle maxima."""

import hashlib
import itertools
import json
from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parent
RADIO = ROOT.parent / "2026-12-07_huong3_ran_validation"
BUDGET_SPLITS = {60: ("3/2", "2/3"), 64: ("4/2", "3/3", "2/4")}


def read_verified():
    path = ROOT / "raw.jsonl"
    raw = path.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == (ROOT / "raw.sha256").read_text().split()[0]
    rows = [json.loads(line) for line in raw.splitlines()]
    assert [r["id"] for r in rows] == list(range(672))
    return rows


@cache
def exhaustive_vectors(peaks):
    """Independent Cartesian enumeration without the generator's prefix recursion."""
    n = len(peaks)
    return tuple(a for a in itertools.product(*(range(p + 1) for p in peaks))
                 if sum(a) >= 20 and all(sum(a[u:v]) <= 2 * (v - u) + 3
                                         for u in range(n) for v in range(u + 1, n + 1)))


def cohort_misses(arrivals, service, initial, deadline):
    """Independent score via cumulative capacity and number of packets ahead."""
    q, misses = initial, 0
    for t, a in enumerate(arrivals):
        ahead_and_current = q + a
        through_due = sum(service[t:t + deadline])
        misses += min(a, max(0, ahead_and_current - through_due))
        q = max(0, ahead_and_current - service[t])
    return misses


def audit_exact(row):
    vectors = exhaustive_vectors(tuple(row["peaks"]))
    radius = row["clock_radius"]
    floor = row["floor"]
    shifts = [tuple(floor[max(0, min(len(floor) - 1, i - j))] for i in range(len(floor)))
              for j in range(-radius, radius + 1)]
    exact = [(cohort_misses(a, s, row["backlog"], row["deadline_slots"]), sum(a))
             for s, a in itertools.product(shifts, vectors)]
    assert len(vectors) == row["feasible_arrivals"]
    assert len(exact) == row["oracle_trace_shift_pairs"]
    assert max(m for m, n in exact) == row["worst_misses"]
    ratio = row["worst_ratio_witness"]
    assert max(Fraction(m, n) for m, n in exact) == Fraction(ratio["misses"], ratio["count"])
    assert cohort_misses(row["arrivals"], row["actual_service"], row["backlog"], row["deadline_slots"]) == row[
        "actual_misses"]
    assert all(row["uncompressed_bound"] <= x["bound"] and
               len(bytes.fromhex(x["edge_wire"] + x["ran_wire"])) == x["bytes"]
               for x in row["compact"].values())


def approved(row, split):
    return 20 * row["compact"][split]["bound"] <= row["n_min"]


def safe(row):
    return 20 * row["actual_misses"] <= row["eligible"]


def opportunity(rows, splits):
    compliant = [r for r in rows if safe(r)]
    by_split = {s: sum(approved(r, s) for r in compliant) for s in splits}
    union = sum(any(approved(r, s) for s in splits) for r in compliant)
    return {"eligible": len(rows), "compliant": len(compliant), "by_split": by_split,
            "best_fixed": max(by_split.values()), "offline_union": union, "gap": union - max(by_split.values())}


def compare_alignment(rows):
    factor_names = ("burst_slots", "outage_slots", "outage_floor", "deadline_slots", "backlog", "clock_radius")
    groups = defaultdict(list)
    cells = defaultdict(list)
    for r in rows:
        groups[tuple(r[f] for f in factor_names)].append(r)
        cells[r["deadline_slots"], r["alignment_slots"]].append(r)
    effects = Counter()
    for g in groups.values():
        assert sorted(r["alignment_slots"] for r in g) == list(range(-3, 4))
        assert len({(r["eligible"], sum(r["actual_service"])) for r in g}) == 1
        effects["miss_changes"] += len({r["actual_misses"] for r in g}) > 1
        effects["compliance_changes"] += len({safe(r) for r in g}) > 1
        winners = {winner(r) for r in g}
        effects["winner_changes"] += len(winners) > 1
        effects["edge_and_ran_win"] += {"Edge", "RAN"} <= winners
        effects["marginal_size_changes"] += len({values(r) for r in g}) > 1
    chart = {}
    for (d, a), members in sorted(cells.items()):
        chart[f"{d}/{a}"] = {
            "episodes": len(members), "miss_pct": mean(100 * r["actual_misses"] / r["eligible"] for r in members),
            "winner": {label: sum(winner(r) == label for r in members) for label in ("Edge", "RAN", "Tie")},
        }
    witness = next((g for g in groups.values() if {"Edge", "RAN"} <= {winner(r) for r in g}), [])
    return {"groups": len(groups), **effects, "chart": chart,
            "first_switching_group": [{"id": r["id"], "offset": r["alignment_slots"],
              "miss": r["actual_misses"], "value": values(r), "decision": [approved(r, s) for s in ("2/2", "3/2", "2/3")]}
              for r in witness]}


def values(row):
    base = row["compact"]["2/2"]["bound"]
    return tuple(base - row["compact"][s]["bound"] for s in ("3/2", "2/3"))


def winner(row):
    edge, ran = values(row)
    if edge == ran:
        return "Tie"
    return "Edge" if edge > ran else "RAN"


def diagnostics(rows):
    scopes = {"all": rows, "compliant": [r for r in rows if safe(r)]}
    summaries = {}
    for label, subset in scopes.items():
        pack = {}
        for name, new in (("Edge", "3/2"), ("RAN", "2/3")):
            vals = [r["compact"]["2/2"]["bound"] - r["compact"][new]["bound"] for r in subset]
            pack[name] = {
                "mean_packets": mean(vals), "min_packets": min(vals), "max_packets": max(vals),
                "negative": sum(v < 0 for v in vals), "zero": sum(v == 0 for v in vals),
                "positive": sum(v > 0 for v in vals),
                "gained": sum(approved(r, new) and not approved(r, "2/2") for r in subset),
                "lost": sum(approved(r, "2/2") and not approved(r, new) for r in subset),
            }
        summaries[label] = {"episodes": len(subset), "approval_2_2": sum(approved(r, "2/2") for r in subset),
                            "winner": dict(Counter(winner(r) for r in subset)), **pack}
    groups = defaultdict(list)
    for r in scopes["compliant"]:
        if approved(r, "2/2"):
            continue
        headroom = Fraction(1, 20) - Fraction(r["actual_misses"], r["eligible"])
        groups["true_headroom_<2.5pp" if headroom < Fraction(1, 40) else "true_headroom_≥2.5pp"].append(r)
        ex = r["compact"]["2/2"]["bound"] - r["n_min"] // 20
        groups["excess_1" if ex == 1 else "excess_2–3" if ex <= 3 else "excess_≥4"].append(r)
    h2 = {}
    keys = ("true_headroom_<2.5pp", "true_headroom_≥2.5pp", "excess_1", "excess_2–3", "excess_≥4")
    for k in keys:
        g = groups[k]
        h2[k] = {"episodes": len(g), "rescued": sum(any(approved(r, s) for s in ("3/2", "2/3")) for r in g),
                 "mean_best_improvement": mean(max(values(r)) for r in g) if g else None}
    return summaries, h2


def decomposition(rows):
    spans = ["actual_misses", "worst_misses", "uncompressed_bound"]
    safe_rows = [r for r in rows if safe(r)]
    gates = {}
    for label, gate in (
        ("realized", lambda r: True),
        ("exact_robust_ratio", lambda r: 20 * r["worst_ratio_witness"]["misses"] <= r["worst_ratio_witness"]["count"]),
        ("robust_count_div_n_min", lambda r: 20 * r["worst_misses"] <= r["n_min"]),
        ("uncompressed", lambda r: 20 * r["uncompressed_bound"] <= r["n_min"]),
        ("symmetric_64", lambda r: approved(r, "3/3")),
    ):
        gates[label] = sum(gate(r) for r in safe_rows)
    stages = {}
    for key, subset in (("all", rows), ("compliant", safe_rows)):
        parts = [tuple(r[x] for x in spans) + (r["compact"]["3/3"]["bound"],) for r in subset]
        stages[key] = {
            "episodes": len(subset), "mean_counts": [mean(p[i] for p in parts) for i in range(4)],
            "positive_steps": [sum(p[i + 1] > p[i] for p in parts) for i in range(3)],
            "mean_steps": [mean(p[i + 1] - p[i] for p in parts) for i in range(3)],
            "max_steps": [max(p[i + 1] - p[i] for p in parts) for i in range(3)],
        }
        assert all(list(p) == sorted(p) for p in parts)
    return gates, stages


def main():
    rows = read_verified()
    for r in rows:
        audit_exact(r)
    assert all(not approved(r, s) for r in rows if not safe(r) for s in r["compact"])
    exposures = json.loads((RADIO / "allocation_ceiling.json").read_text())["totals"]
    assert exposures["hybrid"]["fixed_edge_2"] == exposures["hybrid"]["union"] == 322
    assert (exposures["bucket"]["fixed_edge_2"], exposures["bucket"]["union"]) == (309, 313)
    totals = {str(b): opportunity(rows, splits) for b, splits in BUDGET_SPLITS.items()}
    groups = defaultdict(list)
    for r in rows:
        groups[r["deadline_slots"], r["clock_radius"]].append(r)
    strata = {str(b): {f"{d}/{j}": opportunity(g, splits) for (d, j), g in sorted(groups.items())}
              for b, splits in BUDGET_SPLITS.items()}
    alignment = compare_alignment(rows)
    marginal, headroom = diagnostics(rows)
    gates, stages = decomposition(rows)
    output = {
        "oracle_independent_rows": len(rows), "oracle_exact_trace_shift_cases": sum(r["oracle_trace_shift_pairs"] for r in rows),
        "false_approvals": 0, "eligibility": {"compliant": sum(safe(r) for r in rows), "total": len(rows)},
        "known_baseline_64b8ms": exposures, "opportunity": totals, "opportunity_by_deadline_clock": strata,
        "alignment": alignment, "marginal": marginal, "rescue_bins": headroom,
        "decision_funnel": gates, "count_decomposition": stages,
    }
    with (ROOT / "summary.json").open("x", encoding="utf-8") as out:
        out.write(json.dumps(output, indent=2, ensure_ascii=False) + "\n")
    print(f"Independent Cartesian/queue audit matched {len(rows)} coordinates and "
          f"{output['oracle_exact_trace_shift_cases']} feasible trace-offset evaluations.")
    print(json.dumps({k: output[k] for k in ("eligibility", "opportunity", "marginal", "decision_funnel")},
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
