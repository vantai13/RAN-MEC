"""Independent audit. This module neither imports the runner nor uses the P1 verifier."""
from __future__ import annotations

from functools import cache
import hashlib
import json
from pathlib import Path
import struct

ROOT = Path(__file__).resolve().parent
HEADER = struct.Struct("!4sBBBBIHHHH")
SLOT = struct.Struct("!HH")


@cache
def arrival_table(peaks, rate=2, burst=3):
    size = len(peaks)
    costs = [[0] * (size + 1) for _ in range(size)]
    for start in range(size):
        for stop in range(start + 1, size + 1):
            width = stop - start
            options = []
            for mask in range(1 << (width - 1)):
                boundaries = [start]
                boundaries.extend(start + j + 1 for j in range(width - 1) if mask & (1 << j))
                boundaries.append(stop)
                options.append(sum(min(sum(peaks[u:v]), rate * (v - u) + burst)
                                   for u, v in zip(boundaries, boundaries[1:])))
            costs[start][stop] = min(options)
    return tuple(map(tuple, costs))


def cohorts(arrivals, service, q, deadline):
    missed = 0
    for t, a in enumerate(arrivals):
        served_by_deadline = sum(service[t:t + deadline])
        missed += min(a, max(0, q + a - served_by_deadline))
        q = max(0, q + a - service[t])
    return missed


def robust_bound(table, floor, radius, q, deadline):
    scores = []
    n = len(table)
    for offset in range(-radius, radius + 1):
        shifted = [floor[max(0, min(len(floor) - 1, t - offset))] for t in range(len(floor))]
        late = []
        for t in range(n):
            end = t + deadline
            best = max(q + table[0][t + 1] - sum(shifted[:end]),
                       max(table[u][t + 1] - sum(shifted[u:end]) for u in range(t + 1)))
            late.append(min(table[t][t + 1], max(0, best)))
        dp = [0] * (n + 1)
        for stop in range(1, n + 1):
            dp[stop] = min(dp[start] + min(table[start][stop], sum(late[start:stop]))
                           for start in range(stop))
        scores.append(dp[-1])
    return max(scores)


def decode(message, row, method, domain, context, n, count):
    raw = bytes.fromhex(message)
    fields = HEADER.unpack_from(raw)
    expected = (b"H3L1", 1, method, domain, row["clock_radius"], row["id"], 13, 10, context, 0)
    assert fields == expected
    data = raw[HEADER.size:]
    assert len(data) == count * SLOT.size
    if domain == 0:
        assert SLOT.unpack_from(data) == (2, 3)
        data = data[SLOT.size:]
    result = []
    for stop, value in SLOT.iter_unpack(data):
        assert len(result) < stop <= n
        result.extend([value] * (stop - len(result)))
    assert len(result) == n
    return len(raw), tuple(result)


def audit(rows):
    checked, compliant = 0, 0
    pair_count = 0
    service_profiles = set()
    for i, row in enumerate(rows):
        assert row["id"] == i and row["group"] == i // 7
        assert row["alignment_slots"] == i % 7 - 3 and row["true_shift"] == 0
        assert row["eligible"] == sum(row["arrivals"]) == 23
        assert row["n_min"] == 20
        assert len(row["floor"]) == len(row["actual_service"]) == 13
        assert len(row["peaks"]) == len(row["arrivals"]) == 10
        assert all(a >= b for a, b in zip(row["actual_service"], row["floor"], strict=True))
        assert row["outage_slots"] in (2, 4) and row["floor"][4:4 + row["outage_slots"]] == [
            row["outage_floor"]] * row["outage_slots"]
        assert row["arrivals"] == row["peaks"]
        service_profiles.add(tuple(row["floor"]))
        misses = cohorts(row["arrivals"], row["actual_service"], row["backlog"], row["deadline_slots"])
        assert misses == row["actual_misses"] and row["safe"] == (20 * misses <= row["eligible"])
        compliant += row["safe"]
        plain = arrival_table(tuple(row["peaks"]))
        params = (row["clock_radius"], row["backlog"], row["deadline_slots"])
        assert all(sum(row["arrivals"][u:v]) <= plain[u][v]
                   for v in range(1, 11) for u in range(v))
        bound = robust_bound(plain, row["floor"], *params)
        assert bound == row["uncompressed"] and bound >= misses
        for name, (edge, ran) in {"base": (3, 3), "edge": (4, 3), "ran": (3, 4)}.items():
            fit = row["splits"][name]
            eb, ep = decode(fit["edge_wire"], row, 3, 0, row["n_min"], 10, edge)
            rb, rp = decode(fit["ran_wire"], row, 0, 1, row["backlog"], 13, ran)
            assert fit["bytes"] == eb + rb == (64 if name == "base" else 68)
            assert all(f >= s for f, s in zip(row["floor"], rp, strict=True))
            enc = arrival_table(ep)
            assert all(a >= b for x, y in zip(enc, plain, strict=True)
                       for a, b in zip(x, y, strict=True))
            actual_bound = robust_bound(enc, rp, *params)
            assert actual_bound >= bound and fit["bound"] == actual_bound
            assert fit["approve"] == (20 * actual_bound <= row["n_min"])
            assert row["safe"] or not fit["approve"]
            pair_count += 1
        checked += 1
    assert checked == 4032 and len(service_profiles) == 12
    return {"rows": checked, "compliant": compliant, "uncompressed_checks": checked,
            "recomputed_wire_certificates": pair_count, "service_profiles": len(service_profiles)}


def main():
    for lock in ("lock.sha256", "raw.sha256"):
        for line in (ROOT / lock).read_text(encoding="utf-8").splitlines():
            expected, path = line.split(maxsplit=1)
            with (ROOT / path).open("rb") as file:
                assert hashlib.file_digest(file, "sha256").hexdigest() == expected, path
    with (ROOT / "raw.jsonl").open(encoding="utf-8") as raw:
        result = audit(json.loads(line) for line in raw)
    with (ROOT / "audit.json").open("x", encoding="utf-8") as out:
        json.dump(result, out, indent=2)
        out.write("\n")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
