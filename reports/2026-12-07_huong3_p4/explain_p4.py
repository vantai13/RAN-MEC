"""Post-audit diagnostics on the already scored P4 panel."""
from collections import Counter

import numpy as np

from core import P1, ROOT, grid, matrix, p1, profiles, read_jsonl, small_dp, verify, witness, write_jsonl
from run_p4 import SPLITS


def slack(peak, floor, e, r):
    return sum(a - b for a, b in zip(e, peak, strict=True)) + sum(a - b for a, b in zip(floor, r, strict=True))


def diagnostics():
    for old, row in zip(read_jsonl(P1 / "raw.jsonl"), read_jsonl(ROOT / "segmentation.jsonl"), strict=True):
        for e, r in SPLITS:
            split = f"{e}/{r}"
            st = row["splits"][split]["values"]
            if st["joint"]["bound"] >= st["dp"]["bound"]:
                continue
            peak, floor = tuple(old["peaks"]), tuple(old["floor"])
            es = tuple(profiles(peak, e - 1, True))
            rs = tuple(profiles(floor, r, False))
            dp_e, dp_r, _, _ = small_dp(old, (e, r))
            base_slack = slack(peak, floor, dp_e, dp_r)
            mats = np.asarray([matrix(values, p1.RATE, p1.BURST) for values in es])
            scores = grid(mats, np.asarray(rs), row["clock_radius"], row["backlog"], row["deadline_slots"])
            equal = [int(scores[i, j]) for i, ee in enumerate(es) for j, rr in enumerate(rs)
                     if slack(peak, floor, ee, rr) == base_slack]
            assert min(equal) <= st["dp"]["bound"]
            assert int(np.min(scores)) == st["joint"]["bound"]
            record = {"id": row["id"], "split": split, "alignment": row["alignment_slots"],
                      "deadline": row["deadline_slots"], "clock_radius": row["clock_radius"],
                      "compliant": row["compliant"], "dp": st["dp"]["bound"], "joint": st["joint"]["bound"],
                      "best_equal_slack": min(equal), "dp_slack": base_slack,
                      "approve_threshold": row["n_min"] // 20}
            if row["compliant"] and st["joint"]["approve"] and not st["dp"]["approve"]:
                record["min_approved_extra_slack"] = min(slack(peak, floor, es[i], rs[j])
                                                         for i, j in zip(*np.nonzero(scores <= record["approve_threshold"]))) - base_slack
                paths = {}
                for method in ("dp", "joint"):
                    chosen = st[method]
                    ee = tuple(v for (u, end), (_, v) in zip(
                        zip((0, *chosen["edge_cuts"][:-1]), chosen["edge_cuts"]),
                        p1.bin_values(peak, chosen["edge_cuts"], True), strict=True) for _ in range(end-u))
                    rr = tuple(v for (u, end), (_, v) in zip(
                        zip((0, *chosen["ran_cuts"][:-1]), chosen["ran_cuts"]),
                        p1.bin_values(floor, chosen["ran_cuts"], False), strict=True) for _ in range(end-u))
                    w = witness(matrix(ee, p1.RATE, p1.BURST), rr, row["clock_radius"], row["backlog"], row["deadline_slots"])
                    paths[method] = {"edge_cuts": chosen["edge_cuts"], "ran_cuts": chosen["ran_cuts"],
                                     "edge_profile": ee, "service_floor": rr, "certificate": w}
                record["trace"] = paths
            yield record


def main():
    for lock in ("raw.sha256", "source.sha256", "input.sha256", "design.sha256"):
        verify(lock)
    path = ROOT / "diagnostics.jsonl"
    write_jsonl(path, diagnostics())
    records = read_jsonl(path)
    for e, r in SPLITS:
        split = f"{e}/{r}"
        matches = [row for row in records if row["split"] == split]
        rescues = [row for row in matches if "trace" in row]
        print(split, "lower_bounds", len(matches), "rescues", len(rescues),
              "rescued_by_equal_profile_slack", sum(row["min_approved_extra_slack"] == 0 for row in rescues),
              "remaining_margin_on_compliant_improved_nonapproved", dict(Counter(
                  row["joint"] - row["approve_threshold"] for row in matches
                  if row["compliant"] and row["joint"] > row["approve_threshold"])))


if __name__ == "__main__":
    main()
