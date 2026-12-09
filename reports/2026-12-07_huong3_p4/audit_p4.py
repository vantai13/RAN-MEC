"""Rescore raw witnesses and selected exhaustive minima with frozen reference code."""
import hashlib
import itertools
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent
P1 = ROOT.with_name("2026-12-07_huong3_p1")
LARGE = ROOT.with_name("2026-12-07_huong3_long_paper")
sys.path.insert(0, str(P1))

import p1


def rows(path):
    with path.open() as source:
        return [json.loads(line) for line in source]


def guard():
    for filename in ("design.sha256", "input.sha256", "source.sha256", "raw.sha256"):
        for line in (ROOT / filename).read_text().splitlines():
            expected, path = line.split(maxsplit=1)
            with (ROOT / path).open("rb") as input_file:
                assert hashlib.file_digest(input_file, "sha256").hexdigest() == expected, path


def old_matrix(peak, rate, burst):
    return p1.close_intervals(p1.raw_arrival_envelope(peak, rate, burst))


def unpack(values, stops, upper):
    result = []
    for start, stop in zip([0, *stops[:-1]], stops, strict=True):
        assert start < stop <= len(values)
        value = (max if upper else min)(values[start:stop])
        result += [value] * (stop - start)
    assert len(result) == len(values)
    return tuple(result)


def masks(values, records, upper):
    n = len(values)
    result = set()
    for mask in range(1 << (n - 1)):
        if mask.bit_count() == records - 1:
            stops = [cut + 1 for cut in range(n - 1) if mask & (1 << cut)] + [n]
            result.add(unpack(values, stops, upper))
    return sorted(result)


def check_segmentation(old, new):
    records_checked, exhaustive_pairs = 0, 0
    full_matches = 0
    for prior, outcome in zip(old, new, strict=True):
        i = prior["id"]
        arr0 = old_matrix(prior["peaks"], p1.RATE, p1.BURST)
        lock = (prior["clock_radius"], prior["backlog"], prior["deadline_slots"])
        actual = p1.packet_misses(prior["arrivals"], prior["actual_service"], lock[1], lock[2])
        assert i == outcome["id"] and actual == outcome["actual_misses"]
        assert outcome["compliant"] == (20 * actual <= prior["eligible"])
        assert p1.certify(arr0, prior["floor"], *lock) == outcome["uncompressed_bound"]
        full_matches += 1
        for split, row in outcome["splits"].items():
            er, rr = map(int, split.split("/"))
            assert row["bytes"] == 40 + 4 * (er + rr)
            arms = {}
            for mode, value in row["values"].items():
                if mode == "full":
                    e, r = tuple(prior["peaks"]), tuple(prior["floor"])
                else:
                    assert len(value["edge_cuts"]) == er - 1 and len(value["ran_cuts"]) == rr
                    e = unpack(prior["peaks"], value["edge_cuts"], True)
                    r = unpack(prior["floor"], value["ran_cuts"], False)
                arm_mat = old_matrix(e, p1.RATE, p1.BURST)
                assert all(arm_mat[u][v] >= arr0[u][v] for u in range(len(e)) for v in range(u + 1, len(e) + 1))
                assert all(a <= b for a, b in zip(r, prior["floor"], strict=True))
                # Repack using the committed wire layout and read its payload using struct.
                if mode != "full":
                    head0, head1 = p1.serialize(i, prior["peaks"], prior["floor"], lock[0], lock[1], er, rr)
                    payloads = []
                    for stops, profile in ((value["edge_cuts"], e), (value["ran_cuts"], r)):
                        payloads.append(b"".join(p1.SLOT.pack(end, profile[end - 1]) for end in stops))
                    ep = head0[:p1.HEADER.size + p1.SLOT.size] + payloads[0]
                    rp = head1[:p1.HEADER.size] + payloads[1]
                    assert len(ep + rp) == row["bytes"]
                    assert p1.SLOT.unpack_from(ep, p1.HEADER.size) == (p1.RATE, p1.BURST)
                bound = p1.certify(arm_mat, r, *lock)
                assert value["bound"] == bound and bound >= actual, (i, split, mode)
                assert (bound * 20 <= prior["n_min"]) == value["approve"]
                arms[mode] = e, r
                records_checked += 1
            assert arms["edge"][1] == arms["dp"][1] and arms["ran"][0] == arms["dp"][0]
            if i in (0, 3, 39, 95, 134, 170, 218, 291, 326, 393, 483, 579, 647, 671):
                edge_options, ran_options = masks(prior["peaks"], er - 1, True), masks(prior["floor"], rr, False)
                force_e, force_r = arms["dp"]
                edge_min, ran_min, joint_min = float("inf"), float("inf"), float("inf")
                for e in edge_options:
                    m = old_matrix(e, p1.RATE, p1.BURST)
                    for r in ran_options:
                        value = p1.certify(m, r, *lock)
                        if e == force_e:
                            ran_min = min(ran_min, value)
                        if r == force_r:
                            edge_min = min(edge_min, value)
                        joint_min = min(joint_min, value)
                        exhaustive_pairs += 1
                assert [row["values"][mode]["bound"] for mode in ("edge", "ran", "joint")] == [
                    edge_min, ran_min, joint_min]
                assert row["counts"]["decoded_pairs"] == len(edge_options) * len(ran_options)
            if "trace" in row:
                for mode in ("dp", "joint"):
                    item = row["trace"][mode]
                    e, r = arms[mode]
                    mat = old_matrix(e, p1.RATE, p1.BURST)
                    totals = [p1.misses_bound(mat, p1.shifted(r, j), lock[1], lock[2])[0]
                              for j in range(-lock[0], lock[0] + 1)]
                    assert [o["bound"] for o in item["offsets"]] == totals
                    assert item["worst_offsets"] == [j - lock[0] for j, b in enumerate(totals) if b == max(totals)]
                    for detail in item["offsets"]:
                        full_part = detail["partition"]
                        assert full_part[0][0] == 0 and full_part[-1][1] == len(e)
                        assert all(a[1] == b[0] for a, b in zip(full_part, full_part[1:]))
                        assert sum(min(a, z) for u, v, a, z in full_part) == detail["bound"]
    return {"full_inputs": full_matches, "repacked_bounds": records_checked, "independent_pairs": exhaustive_pairs}


def feasible_cartesian(peaks, rate, burst):
    meshes = np.meshgrid(*[np.arange(p + 1, dtype=np.int32) for p in peaks], indexing="ij")
    data = np.column_stack([m.ravel() for m in meshes])
    keep = np.ones(len(data), dtype=bool)
    for u in range(len(peaks)):
        for v in range(u + 1, len(peaks) + 1):
            keep &= data[:, u:v].sum(axis=1) <= rate * (v - u) + burst
    return data[keep]


def check_denominator(records):
    cache = {}
    audits = 0
    for row in records:
        nmin, deadline, radius, initial = (row[key] for key in ("n_min", "deadline", "clock_radius", "backlog"))
        env = old_matrix(row["peak"], row["rate"], row["burst"])
        assert p1.certify(env, row["floor"], radius, initial, deadline) == row["full_bound"]
        for w in (row["count_witness"], row["ratio_witness"]):
            assert p1.accepts_arrivals(env, w["arrivals"], nmin)
            assert abs(w["offset"]) <= radius and sum(w["arrivals"]) == w["n"]
            assert p1.packet_misses(w["arrivals"], p1.shifted(row["floor"], w["offset"]), initial, deadline) == w["misses"]
        if row["id"] % 37:
            continue
        key = (tuple(row["peak"]), row["rate"], row["burst"])
        if key not in cache:
            cache[key] = feasible_cartesian(*key)
        source = cache[key]
        a = source[source.sum(axis=1) >= nmin]
        volumes = a.sum(axis=1)
        cap = sum(row["peak"])
        histogram = np.full(cap + 1, -1, dtype=np.int32)
        for j in range(-radius, radius + 1):
            service = p1.shifted(row["floor"], j)
            q = np.full(len(a), initial, dtype=np.int32)
            m = np.zeros(len(a), dtype=np.int32)
            for t in range(a.shape[1]):
                available = sum(service[t:t+deadline])
                m += np.maximum(0, a[:, t] - np.maximum(0, available - q))
                q = np.maximum(0, q + a[:, t] - service[t])
            np.maximum.at(histogram, volumes, m)
        assert row["maxima_by_volume"] == histogram[nmin:].tolist()
        assert row["traces"] == len(a)
        audits += 1
    return {"certificate_rows": len(records), "exact_volume_histograms": audits, "packet_witnesses": 2 * len(records)}


def check_frontier(records):
    frozen = {r["case"]["id"]: r["case"] for r in rows(LARGE / "holdout.jsonl")}
    p1_by_id = {r["id"]: r for r in rows(P1 / "raw.jsonl")}
    audited = 0
    for row in records:
        if row["id"] not in (0, 5, 107, 324, 647):
            continue
        e, r = row["split"]
        if row["panel"] == "P1":
            case = p1_by_id[row["id"]]
            ep, rp = p1.serialize(case["id"], case["peaks"], case["floor"], case["clock_radius"], case["backlog"], e, r)
            peak = p1.unpack_profile(ep[p1.HEADER.size+p1.SLOT.size:], p1.T)
            floor = p1.unpack_profile(rp[p1.HEADER.size:], p1.HORIZON)
            rate, burst, radius = p1.RATE, p1.BURST, case["clock_radius"]
        else:
            case = frozen[row["id"]]
            ep = p1.adaptive_stops(case["cap"], e - 1, case["phase"], True, len(case["cap"]))
            rp = p1.adaptive_stops(case["floor"], r, case["phase"], False, len(case["floor"]))
            peak, floor = unpack(case["cap"], list(ep), True), unpack(case["floor"], list(rp), False)
            rate, burst, radius = case["rate"], case["burst"], case["jitter"]
        assert p1.certify(old_matrix(peak, rate, burst), floor, radius, case["backlog"], row["deadline"]) == row["bound"]
        assert row["spent"] == 40 + 4 * (e + r) <= row["budget"]
        audited += 1
    return {"independent_frontier_rows": audited}


def main():
    guard()
    results = {
        "segmentation": check_segmentation(rows(P1 / "raw.jsonl"), rows(ROOT / "segmentation.jsonl")),
        "denominator": check_denominator(rows(ROOT / "denominator.jsonl")),
        "frontier": check_frontier(rows(ROOT / "frontier.jsonl")),
    }
    with (ROOT / "audit.json").open("x") as file:
        json.dump(results, file, indent=2)
        file.write("\n")
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
