"""Generate raw P4 results without revising frozen artifacts."""
import argparse
import itertools
import json
import math
import time

import numpy as np

from core import (DESIGN, LARGE, P1, ROOT, approved, bound, fast_profile, grid, matrix,
                  p1, profiles, read_jsonl, sha, small_dp, split_for_budget, verify,
                  wire_bytes, witness, write_jsonl)

SPLITS = tuple(map(tuple, DESIGN["p4_splits"]))
CAPS = DESIGN["frontier_caps"]
PRIMARY = tuple(DESIGN["primary_split"])


def eval_bound(table, floor, row, deadline):
    return int(bound(np.asarray(table), np.asarray(floor), row["clock_radius"], row["backlog"], deadline))


def reproduce_p1(legacy):
    old_followup = read_jsonl(P1 / "diagnostic_68b.jsonl")
    from analyze_p1 import audit_exact
    for row, generated, finer in zip(legacy, p1.case_rows(), old_followup, strict=True):
        assert json.dumps(generated, sort_keys=True) == json.dumps(row, sort_keys=True), row["id"]
        audit_exact(row)
        for i, split in enumerate(((4, 3), (3, 4))):
            ep, radio, _, _ = small_dp(row, split)
            val = p1.certify(p1.envelope(ep), radio, row["clock_radius"], row["backlog"], row["deadline_slots"])
            assert (row["compact"]["3/3"]["bound"] - val == finer["fine_margins"][i] and
                    approved(val, row["n_min"]) == finer["approved"][i]), (row["id"], split)
    print("P1 replay: all 672 original rows/wires, independent exact audit and 1,344 68-byte refinements match.", flush=True)


def encoded_optima(row, split, full_arrival):
    e, r = split
    peak, floor = tuple(row["peaks"]), tuple(row["floor"])
    dp_e, dp_r, dp_e_cuts, dp_r_cuts = small_dp(row, split)
    e_profiles = profiles(peak, e - 1, True)
    r_profiles = profiles(floor, r, False)
    e_values, r_values = tuple(e_profiles), tuple(r_profiles)
    e_idx, r_idx = e_values.index(dp_e), r_values.index(dp_r)
    arrivals = np.asarray([matrix(values, p1.RATE, p1.BURST) for values in e_values])
    radio = np.asarray(r_values)
    assert np.all(arrivals >= np.asarray(full_arrival))
    assert np.all(radio <= np.asarray(floor))
    scores = grid(arrivals, radio, row["clock_radius"], row["backlog"], row["deadline_slots"])
    dp = int(scores[e_idx, r_idx])
    assert dp == p1.certify(matrix(dp_e, p1.RATE, p1.BURST), dp_r,
                            row["clock_radius"], row["backlog"], row["deadline_slots"])
    key = f"{e}/{r}"
    if key in row["compact"]:
        assert dp == row["compact"][key]["bound"], (row["id"], key)
    e_opt = int(np.argmin(scores[:, r_idx]))
    r_opt = int(np.argmin(scores[e_idx, :]))
    ej, rj = map(int, np.unravel_index(np.argmin(scores), scores.shape))
    if int(scores[e_opt, r_idx]) == dp:
        e_opt = e_idx
    if int(scores[e_idx, r_opt]) == dp:
        r_opt = r_idx
    if int(scores[ej, rj]) == dp:
        ej, rj = e_idx, r_idx

    def selection(i, j):
        return {"bound": int(scores[i, j]),
                "edge_cuts": dp_e_cuts if i == e_idx else e_profiles[e_values[i]],
                "ran_cuts": dp_r_cuts if j == r_idx else r_profiles[r_values[j]]}

    result = {"dp": selection(e_idx, r_idx), "edge": selection(e_opt, r_idx),
              "ran": selection(e_idx, r_opt), "joint": selection(ej, rj),
              "full": {"bound": row["uncompressed_bound"]}}
    assert np.all(scores >= row["uncompressed_bound"])
    assert result["joint"]["bound"] <= min(result["edge"]["bound"], result["ran"]["bound"])
    raw_count = math.comb(len(peak) - 1, e - 2) * math.comb(len(floor) - 1, r - 1)
    counts = {"partitions": raw_count, "decoded_pairs": int(scores.size),
              "edge_profiles": len(e_profiles), "ran_profiles": len(r_profiles)}
    for value in result.values():
        value["approve"] = approved(value["bound"], row["n_min"])
    info = {"values": result, "counts": counts, "bytes": wire_bytes(e, r)}
    if split == PRIMARY:
        dp_mat = arrivals[e_idx].tolist()
        dp_witness = witness(dp_mat, dp_r, row["clock_radius"], row["backlog"], row["deadline_slots"])
        joint_witness = witness(arrivals[ej].tolist(), r_values[rj], row["clock_radius"],
                                row["backlog"], row["deadline_slots"])
        gain_by_slot = []
        for k, (encoded, original) in enumerate(zip(dp_r, floor, strict=True)):
            if encoded < original:
                bumped = list(dp_r)
                bumped[k] += 1
                gain = dp - eval_bound(dp_mat, bumped, row, row["deadline_slots"])
                assert gain >= 0
                gain_by_slot.append([k, gain, original - encoded])
        assert dp == dp_witness["bound"] and result["joint"]["bound"] == joint_witness["bound"]
        info["trace"] = {"dp": dp_witness, "joint": joint_witness, "one_packet_service_refinement": gain_by_slot}
    return info


def p1_rows(rows):
    for row in rows:
        full_arrival = matrix(tuple(row["peaks"]), p1.RATE, p1.BURST)
        axes = ("alignment_slots", "burst_slots", "outage_slots", "outage_floor",
                "deadline_slots", "backlog", "clock_radius")
        output = {key: row[key] for key in ("id", *axes, "n_min", "eligible", "actual_misses", "uncompressed_bound")}
        output["compliant"] = approved(row["actual_misses"], row["eligible"])
        output["splits"] = {f"{e}/{r}": encoded_optima(row, (e, r), full_arrival) for e, r in SPLITS}
        yield output


def p1_frontier(rows):
    for row in rows:
        for budget in CAPS:
            split = split_for_budget(budget, p1.T, p1.HORIZON)
            if split is None:
                continue
            ep, service, _, _ = small_dp(row, split)
            score = eval_bound(matrix(ep, p1.RATE, p1.BURST), service, row, row["deadline_slots"])
            assert row["uncompressed_bound"] <= score
            yield {"panel": "P1", "id": row["id"], "deadline": row["deadline_slots"],
                   "budget": budget, "spent": wire_bytes(*split), "split": split, "kind": "balanced",
                   "compliant": approved(row["actual_misses"], row["eligible"]),
                   "bound": score, "approve": approved(score, row["n_min"]),
                   "full_approve": approved(row["uncompressed_bound"], row["n_min"])}


def large_frontier(rows):
    control = {row["id"]: row for row in read_jsonl(LARGE / "holdout_allocation.jsonl") if row["method"] == "hybrid"}
    for record in rows:
        case = record["case"]
        t, horizon = len(case["cap"]), len(case["floor"])
        scores = {(r["method"], r["budget"], r["deadline"]): r for r in record["scores"]}
        full_inputs = np.asarray(matrix(tuple(case["cap"]), case["rate"], case["burst"]))
        nmin = case["floor_volume"]
        for budget, kind in [*((b, "balanced") for b in CAPS), (64, "frozen_2_4")]:
            split = (2, 4) if kind == "frozen_2_4" else split_for_budget(budget, t, horizon)
            if split is None:
                continue
            ep, _ = fast_profile(case["cap"], split[0] - 1, case["phase"], True)
            service, _ = fast_profile(case["floor"], split[1], case["phase"], False)
            arr = np.asarray(matrix(ep, case["rate"], case["burst"]))
            assert np.all(arr >= full_inputs) and all(s <= x for s, x in zip(service, case["floor"], strict=True))
            for d in DESIGN["larger_deadlines"]:
                reference = scores["full", 64, d]
                value = int(bound(arr, np.asarray(service), case["jitter"], case["backlog"], d))
                if budget in (64, 80, 96) and kind == "balanced":
                    assert value == scores["hybrid", budget, d]["bound_miss"], (case["id"], budget, d)
                if kind == "frozen_2_4" and d == 8:
                    assert value == control[case["id"]]["bound_miss"], case["id"]
                assert reference["bound_miss"] <= value
                yield {"panel": "larger", "id": case["id"], "deadline": d,
                       "family": case["family"], "budget": budget, "spent": wire_bytes(*split),
                       "split": split, "kind": kind, "compliant": bool(reference["safe"]),
                       "bound": value, "approve": approved(value, nmin), "full_approve": bool(reference["approve"])}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("step", choices=("replay", "segmentation", "frontier"))
    args = parser.parse_args()
    verify("design.sha256")
    verify()
    verify("source.sha256")
    rows = read_jsonl(P1 / "raw.jsonl")
    assert len(rows) == DESIGN["inputs"]["p1_cases"]
    start = time.perf_counter()
    if args.step == "replay":
        reproduce_p1(rows)
        return
    if args.step == "segmentation":
        path = ROOT / "segmentation.jsonl"
        raw = p1_rows(rows)
    else:
        large = read_jsonl(LARGE / "holdout.jsonl")
        assert len(large) == DESIGN["inputs"]["larger_cases"]
        path = ROOT / "frontier.jsonl"
        raw = itertools.chain(p1_frontier(rows), large_frontier(large))
    write_jsonl(path, raw)
    print(f"{path.name} {sha(path)} in {time.perf_counter()-start:.2f}s")


if __name__ == "__main__":
    main()
