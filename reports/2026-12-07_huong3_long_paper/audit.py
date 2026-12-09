"""Independent reconstruction of episode labels, selected bounds and main comparisons."""

import csv
import hashlib
import json
import struct
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def hash_file(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def packet_truth(case, deadline):
    # Individual packet rank in FIFO equals its index at the service boundary.
    admitted_at = [-1000] * case["backlog"] + [
        i for i, count in enumerate(case["arrivals"]) for _ in range(count)
    ]
    served = 0
    late = 0
    for t, slots in enumerate(case["service"]):
        available = sum(a <= t for a in admitted_at)
        next_served = min(available, served + slots)
        late += sum(0 <= a <= t - deadline for a in admitted_at[served:next_served])
        served = next_served
    return late + sum(a >= 0 for a in admitted_at[served:])


def unpack_runs(payload):
    out = []
    for end, value in struct.iter_unpack("!HH", payload):
        assert len(out) < end
        out += [value] * (end - len(out))
    return out


def close(table, n):
    for end in range(1, n + 1):
        for start in range(end - 1, -1, -1):
            for mid in range(start + 1, end):
                table[start, end] = min(table[start, end], table[start, mid] + table[mid, end])


def arrival_matrix(method, case, blob):
    if method == "full":
        peak = case["cap"]
        lines = [(case["rate"], case["burst"])]
        return {(i, j): min(sum(peak[i:j]), lines[0][0] * (j - i) + lines[0][1])
                for i in range(48) for j in range(i + 1, 49)}
    cursor = blob[20:]
    bucket = (0, 65535)
    if method in ("hybrid", "hybrid_segment"):
        bucket = struct.unpack_from("!HH", cursor, 0)
        cursor = cursor[4:]
    if method == "bucket":
        rates = list(struct.iter_unpack("!HH", cursor))
        return {(i, j): min(r * (j - i) + b for r, b in rates)
                for i in range(48) for j in range(i + 1, 49)}
    if method in ("segment", "hybrid_segment"):
        sections = []
        offset = 0
        for end, peak, volume in struct.iter_unpack("!BBH", cursor):
            sections.append((set(range(offset, end)), peak, volume))
            offset = end
        return {(i, j): min(bucket[0] * (j - i) + bucket[1], sum(
            min(len(set(range(i, j)) & index) * peak, volume) for index, peak, volume in sections
        )) for i in range(48) for j in range(i + 1, 49)}
    forecast = unpack_runs(cursor)
    if method == "hybrid":
        limits = bucket
    else:
        limits = (0, 65535)
    return {(i, j): min(sum(forecast[i:j]), limits[0] * (j - i) + limits[1])
            for i in range(48) for j in range(i + 1, 49)}


def audit_bound(case, method, wire, deadline):
    if method == "full":
        floor = case["floor"]
        edge = b""
    else:
        floor = unpack_runs(bytes.fromhex(wire["ran"])[20:])
        edge = bytes.fromhex(wire["edge"][method])
    envelope = arrival_matrix(method, case, edge)
    close(envelope, 48)
    candidates = []
    for d in range(-case["jitter"], case["jitter"] + 1):
        beta = [floor[max(0, min(59, i - d))] for i in range(60)]
        misses = []
        for t in range(48):
            available = sum(beta[t:t + deadline])
            extremes = [envelope[u, t + 1] - sum(beta[u:t]) for u in range(t + 1)]
            extremes[0] += case["backlog"]
            misses.append(min(envelope[t, t + 1], max(0, max(extremes) - available)))
        path = {48: 0}
        for u in range(47, -1, -1):
            path[u] = min(path[v] + min(envelope[u, v], sum(misses[u:v])) for v in range(u + 1, 49))
        candidates.append(path[0])
    return max(candidates)


def main():
    for name, expected in json.loads((ROOT / "holdout.lock.json").read_text()).items():
        assert hash_file(ROOT / name) == expected
    raw = ROOT / "holdout.jsonl"
    checksum = (ROOT / "holdout.sha256").read_text().split()[0]
    assert hash_file(raw) == checksum
    labels_checked = fields = sampled = 0
    with (ROOT / "holdout_scores.csv").open(newline="") as csv_file, raw.open() as jsonl:
        csv_reader = iter(csv.DictReader(csv_file))
        for index, line in enumerate(jsonl):
            entry = json.loads(line)
            case = entry["case"]
            assert case["id"] == index
            exact = {d: packet_truth(case, d) for d in (4, 8, 12)}
            labels_checked += len(exact)
            volume = sum(case["arrivals"])
            for score in entry["scores"]:
                row = next(csv_reader)
                for key, value in score.items():
                    assert row[key] == str(value), (index, key, row[key], value)
                    fields += 1
                assert score["truth_miss"] == exact[score["deadline"]]
                assert score["safe"] == int(20 * exact[score["deadline"]] <= volume)
                assert score["approve"] == int(20 * score["bound_miss"] <= case["floor_volume"])
                assert not (score["approve"] and not score["safe"])
                if (index % 27 == 6 and score["budget"] == 64 and score["deadline"] == 8
                        and score["method"] in ("slot", "bucket", "segment", "hybrid", "hybrid_segment", "full")):
                    reconstructed = audit_bound(case, score["method"], entry["wire"]["64"], 8)
                    assert reconstructed == score["bound_miss"], (index, reconstructed, score)
                    sampled += 1
        assert next(csv_reader, None) is None
    primary = defaultdict(dict)
    for encoded in (ROOT / "holdout_allocation.jsonl").read_text().splitlines():
        row = json.loads(encoded)
        primary[row["id"]][row["method"]] = row
    pairs = defaultdict(int)
    by_family = defaultdict(lambda: defaultdict(int))
    for rows in primary.values():
        a, b = rows["hybrid"], rows["bucket"]
        assert a["bytes"] == b["bytes"] == 64 and a["safe"] == b["safe"]
        if a["safe"]:
            pair = f"{a['approve']}{b['approve']}"
            pairs[pair] += 1
            by_family[a["family"]][pair] += 1
    report = {"raw_sha": checksum, "truth_labels_checked": labels_checked,
              "field_checks": fields, "independent_bound_checks": sampled,
              "safe_pairs_hybrid_then_bucket": dict(pairs), "safe_pairs_by_family": by_family}
    with (ROOT / "audit.json").open("x", encoding="utf-8") as file:
        json.dump(report, file, indent=2)
        file.write("\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
