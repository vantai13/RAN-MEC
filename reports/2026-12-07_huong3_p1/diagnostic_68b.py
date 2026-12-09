"""Follow-up on starting fidelity, using the already exposed P1 episodes."""

import json
from collections import Counter, defaultdict
from pathlib import Path
from statistics import mean, median

from analyze_p1 import read_verified, safe
from p1 import HEADER, SLOT, HORIZON, T, certify, envelope, serialize, unpack_profile


ROOT = Path(__file__).resolve().parent


def fit(r, edge, ran):
    edge_msg, ran_msg = serialize(r["id"], r["peaks"], r["floor"], r["clock_radius"], r["backlog"], edge, ran)
    peaks = unpack_profile(edge_msg[HEADER.size + SLOT.size:], T)
    service = unpack_profile(ran_msg[HEADER.size:], HORIZON)
    assert all(x <= y for x, y in zip(service, r["floor"], strict=True))
    assert all(x >= y for x, y in zip(peaks, r["peaks"], strict=True))
    bound = certify(envelope(peaks), service, r["clock_radius"], r["backlog"], r["deadline_slots"])
    assert r["uncompressed_bound"] <= bound
    return {"bound": bound, "bytes": len(edge_msg + ran_msg), "floor": service}


def main():
    raw = read_verified()
    rows = []
    for r in raw:
        m = r["compact"]["3/3"]["bound"]
        bound = {f"{e}/{j}": fit(r, e, j) for e, j in ((4, 3), (3, 4))}
        assert all(x["bytes"] == 68 for x in bound.values())
        v_edge, v_ran = (m - x["bound"] for x in bound.values())
        s2 = unpack_profile(bytes.fromhex(r["compact"]["2/2"]["ran_wire"])[HEADER.size:], HORIZON)
        floors = (s2, bound["4/3"]["floor"], bound["3/4"]["floor"])
        lost = [sum(r["floor"]) - sum(s) for s in floors]
        rows.append({"id": r["id"], "safe": safe(r), "alignment_slots": r["alignment_slots"],
                     "outage_slots": r["outage_slots"], "deadline_slots": r["deadline_slots"],
                     "clock_radius": r["clock_radius"], "coarse_margins": [
                         r["compact"]["2/2"]["bound"] - r["compact"][s]["bound"] for s in ("3/2", "2/3")],
                     "fine_margins": [v_edge, v_ran], "base_approve": 20 * m <= r["n_min"],
                     "approved": [20 * x["bound"] <= r["n_min"] for x in bound.values()],
                     "service_slack_by_ran_records": lost})
    with (ROOT / "diagnostic_68b.jsonl").open("x", encoding="utf-8") as out:
        for r in rows:
            out.write(json.dumps(r) + "\n")
    safe_rows = [r for r in rows if r["safe"]]
    assert not any(any(r["approved"]) for r in rows if not r["safe"])
    assert all(r["service_slack_by_ran_records"][2] == 0 for r in rows)
    approved = [sum(r["approved"][i] for r in safe_rows) for i in range(2)]
    union = sum(any(r["approved"]) for r in safe_rows)
    signs = Counter("Edge" if e > s else "RAN" if e < s else "Tie" for e, s in (r["fine_margins"] for r in rows))
    grouping = defaultdict(list)
    for rr, r in zip(raw, rows, strict=True):
        grouping[tuple(rr[k] for k in ("burst_slots", "outage_slots", "outage_floor", "deadline_slots", "backlog", "clock_radius"))].append(r)
    reversal_groups = []
    for g in grouping.values():
        if any(a > b for a, b in (r["fine_margins"] for r in g)) and any(a < b for a, b in (r["fine_margins"] for r in g)):
            reversal_groups.append([r["id"] for r in g])
    summary = {"rows": len(rows), "compliant": len(safe_rows), "winner": signs,
               "bound_mean": [mean(r["fine_margins"][i] for r in rows) for i in range(2)],
               "negative_margins": [sum(r["fine_margins"][i] < 0 for r in rows) for i in range(2)],
               "approve_4_3_3_4": approved, "offline_union": union, "gap": union - max(approved),
               "mean_floor_slack": [mean(r["service_slack_by_ran_records"][i] for r in rows) for i in range(3)],
               "median_floor_slack": [median(r["service_slack_by_ran_records"][i] for r in rows) for i in range(3)],
               "both_winners_across_alignment": len(reversal_groups),
               "first_reversal_group": reversal_groups[0] if reversal_groups else [],
               "no_positive_edge_at_2_2": sum(r["coarse_margins"][0] == 0 for r in rows)}
    with (ROOT / "diagnostic_68b.json").open("x", encoding="utf-8") as out:
        out.write(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
