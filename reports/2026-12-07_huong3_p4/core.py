"""Integer evaluation and codec helpers for the P4 audit."""
import hashlib
import itertools
import json
import sys
from functools import cache
from pathlib import Path

import numpy as np
from numba import njit

ROOT = Path(__file__).resolve().parent
P1 = ROOT.with_name("2026-12-07_huong3_p1")
LARGE = ROOT.with_name("2026-12-07_huong3_long_paper")
sys.path.insert(0, str(P1))

import p1
from experiment_v2 import HEADER, SLOT, adaptive_stops, bin_values, close_intervals, raw_arrival_envelope

DESIGN = json.loads((ROOT / "design.json").read_text())


def sha(path):
    with Path(path).open("rb") as source:
        return hashlib.file_digest(source, "sha256").hexdigest()


def read_jsonl(path):
    with Path(path).open() as source:
        return [json.loads(line) for line in source]


def verify(lock="input.sha256"):
    for line in (ROOT / lock).read_text().splitlines():
        checksum, path = line.split(maxsplit=1)
        if sha(ROOT / path) != checksum:
            raise RuntimeError(f"Input changed: {path}")


def write_jsonl(path, rows):
    with Path(path).open("x", encoding="utf-8") as output:
        for row in rows:
            output.write(json.dumps(row, separators=(",", ":")) + "\n")


@cache
def matrix(peaks, rate, burst):
    return close_intervals(raw_arrival_envelope(peaks, rate, burst))


def approved(bound, count):
    return DESIGN["target_denominator"] * bound <= DESIGN["target_numerator"] * count


def split_for_budget(budget, t, horizon):
    slots = (budget - 2 * HEADER.size) // SLOT.size
    if slots < 3:
        return None
    slots = min(slots, t + 1 + horizon)
    edge = min(t + 1, (slots + 1) // 2)
    ran = min(horizon, slots - edge)
    return slots - ran, ran


def wire_bytes(edge, ran):
    return 2 * HEADER.size + SLOT.size * (edge + ran)


@cache
def profiles(values, segments, upper):
    """Retain one real partition per distinct decoded profile."""
    result = {}
    for inner in itertools.combinations(range(1, len(values)), segments - 1):
        stops = (*inner, len(values))
        expanded = tuple(value for (start, end), (_, value) in
                         zip(zip((0, *inner), stops), bin_values(values, stops, upper), strict=True)
                         for _ in range(end - start))
        result.setdefault(expanded, stops)
    return result


@njit
def on_offset(floor, j):
    prefix = np.zeros(len(floor) + 1, np.int64)
    for i in range(len(floor)):
        prefix[i + 1] = prefix[i] + floor[max(0, min(len(floor) - 1, i - j))]
    return prefix


@njit
def bound_on_prefix(arr, service, initial, deadline):
    t_max = arr.shape[0]
    z_prefix = np.zeros(t_max + 1, np.int64)
    aggregate = np.zeros(t_max + 1, np.int64)
    # The service before arrival cancels after adding the service up to its deadline.
    for t in range(t_max):
        v = t + 1
        residual = initial + arr[0, v]
        for u in range(v):
            residual = max(residual, arr[u, v] + service[u])
        z_prefix[v] = z_prefix[t] + min(arr[t, v], max(0, residual - service[t + deadline]))
        best = z_prefix[v]
        for u in range(v):
            best = min(best, aggregate[u] + min(arr[u, v], z_prefix[v] - z_prefix[u]))
        aggregate[v] = best
    return aggregate[-1]


@njit
def bound(arr, floor, radius, initial, deadline):
    worst = 0
    for j in range(-radius, radius + 1):
        worst = max(worst, bound_on_prefix(arr, on_offset(floor, j), initial, deadline))
    return worst


@njit
def grid(arrivals, floors, radius, initial, deadline):
    scores = np.zeros((len(arrivals), len(floors)), np.int64)
    for i in range(len(floors)):
        for j in range(-radius, radius + 1):
            service = on_offset(floors[i], j)
            for k in range(len(arrivals)):
                score = bound_on_prefix(arrivals[k], service, initial, deadline)
                scores[k, i] = max(scores[k, i], score)
    return scores


@njit
def dp_cuts(values, segments, events, upper):
    """Same lexicographic DP ordering as adaptive_stops, on an active timeline."""
    n = len(values)
    costs = np.zeros((n, n + 1), np.int64)
    infinity = 1 << 40
    for start in range(n):
        total, extreme = 0, values[start]
        for end in range(start + 1, n + 1):
            value = values[end - 1]
            extreme = max(extreme, value) if upper else min(extreme, value)
            total += value
            costs[start, end] = abs(extreme * (end - start) - total) * (n + 1) - int(events[end])
    suffix = np.full((segments + 1, n + 1), infinity, dtype=np.int64)
    choice = np.zeros((segments + 1, n), np.int64)
    suffix[0, n] = 0
    for k in range(1, segments + 1):
        for start in range(n - k + 1):
            for end in range(start + 1, n - k + 2):
                candidate = costs[start, end] + suffix[k - 1, end]
                if candidate < suffix[k, start]:
                    suffix[k, start] = candidate
                    choice[k, start] = end
    cuts = np.zeros(segments, np.int64)
    start = 0
    for k in range(segments, 0, -1):
        start = choice[k, start]
        cuts[segments - k] = start
    return cuts


def fast_profile(values, segments, events, upper):
    marks = np.zeros(len(values) + 1, np.bool_)
    marks[list(events)] = True
    stops = tuple(int(x) for x in dp_cuts(np.asarray(values, dtype=np.int64), segments, marks, upper))
    return decoded(values, stops, upper), stops


def decoded(values, stops, upper):
    payload = b"".join(SLOT.pack(end, value) for end, value in bin_values(values, stops, upper))
    return p1.unpack_profile(payload, len(values))


def small_dp(row, split):
    edge, ran = p1.serialize(row["id"], row["peaks"], row["floor"], row["clock_radius"],
                             row["backlog"], *split)
    assert len(edge + ran) == wire_bytes(*split)
    assert SLOT.unpack_from(edge, HEADER.size) == (p1.RATE, p1.BURST)
    ebody, rbody = edge[HEADER.size + SLOT.size:], ran[HEADER.size:]
    e, r = p1.unpack_profile(ebody, p1.T), p1.unpack_profile(rbody, p1.HORIZON)
    stops = lambda body: tuple(end for end, _ in SLOT.iter_unpack(body))
    return e, r, stops(ebody), stops(rbody)


def witness(arr, floor, radius, initial, deadline):
    """Trace all max ties and min predecessor ties of the existing verifier."""
    all_offsets = []
    n = len(arr)
    for j in range(-radius, radius + 1):
        shifted = p1.shifted(floor, j)
        service = [0, *itertools.accumulate(shifted)]
        cohorts, details = [], []
        for t in range(n):
            v = t + 1
            busy = [(initial + arr[0][v] - service[t], "initial", 0)]
            busy += [(arr[u][v] - (service[t] - service[u]), "cleared", u) for u in range(v)]
            q = max(x[0] for x in busy)
            residual = q - (service[t + deadline] - service[t])
            z = min(arr[t][v], max(0, residual))
            cohorts.append(z)
            details.append({"t": t, "busy_starts": [[kind, u] for value, kind, u in busy if value == q],
                            "deadline_interval": [t, t + deadline], "q": q, "residual": residual,
                            "arrival_cap": arr[t][v], "z": z})
        dp, ties = [0], [[]]
        for v in range(1, n + 1):
            options = [dp[u] + min(arr[u][v], sum(cohorts[u:v])) for u in range(v)]
            best = min(options)
            dp.append(best)
            ties.append([u for u, value in enumerate(options) if value == best])
        edge = n
        partition = []
        while edge:
            start = ties[edge][0]
            interval_cap, cohort_sum = arr[start][edge], sum(cohorts[start:edge])
            partition.append([start, edge, interval_cap, cohort_sum])
            edge = start
        all_offsets.append({"j": j, "bound": dp[-1], "cohorts": details,
                            "partition": partition[::-1], "predecessor_ties": ties})
    max_bound = max(row["bound"] for row in all_offsets)
    return {"bound": max_bound, "worst_offsets": [row["j"] for row in all_offsets if row["bound"] == max_bound],
            "offsets": all_offsets}
