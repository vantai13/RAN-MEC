"""Exact FIFO oracle and matched temporal-alignment exploration."""

import hashlib
import itertools
import json
import sys
from collections import deque
from functools import cache
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BASE = ROOT.parent / "2026-12-07_huong3_long_paper"
sys.path.insert(0, str(BASE))

from experiment_v2 import HEADER, SLOT, adaptive_stops, bin_values, close_intervals, misses_bound, raw_arrival_envelope, shifted

T, HORIZON, CUT = 10, 13, 4
RATE, BURST, MIN_COUNT = 2, 3, 20
SPLITS = ((2, 2), (3, 2), (2, 3), (4, 2), (3, 3), (2, 4))


def verify_sha(filename):
    for line in (ROOT / filename).read_text().splitlines():
        expected, path = line.split(maxsplit=1)
        with (ROOT / path).open("rb") as file:
            got = hashlib.file_digest(file, "sha256").hexdigest()
        if got != expected:
            raise ValueError(f"Changed input: {path}")


def packet_misses(arrivals, capacity, initial, deadline):
    """Pair explicit arrival deadlines with departure slots."""
    waiting = deque([None] * initial)
    late = 0
    for t, available in enumerate(capacity):
        if t < len(arrivals):
            waiting.extend([t + deadline - 1] * arrivals[t])
        for _ in range(min(available, len(waiting))):
            due = waiting.popleft()
            late += due is not None and due < t
    return late + sum(due is not None for due in waiting)


def accepts_arrivals(envelope, arrivals, min_count):
    n = len(arrivals)
    return sum(arrivals) >= min_count and all(
        sum(arrivals[u:v]) <= envelope[u][v] for v in range(1, n + 1) for u in range(v))


def feasible_arrivals(envelope, min_count):
    """Enumerate all feasible integer traces using prefix-sum pruning."""
    n = len(envelope)
    prefix = [0]
    arrivals = []

    def generate():
        t = len(arrivals)
        if t == n:
            if prefix[t] >= min_count:
                yield tuple(arrivals)
            return
        if prefix[t] + envelope[t][n] < min_count:
            return
        # Every interval ending at t+1 bounds the size of the next arrival.
        ceiling = min(envelope[u][t + 1] + prefix[u] - prefix[t] for u in range(t + 1))
        for a in range(ceiling + 1):
            arrivals.append(a)
            prefix.append(prefix[-1] + a)
            yield from generate()
            prefix.pop()
            arrivals.pop()

    return tuple(generate())


@cache
def envelope(peaks):
    return tuple(map(tuple, close_intervals(raw_arrival_envelope(peaks, RATE, BURST))))


@cache
def traces(peaks):
    return feasible_arrivals(envelope(peaks), MIN_COUNT)


def exact_oracle(vectors, floor, offsets, initial, deadline):
    """Maximize miss count and miss fraction independently over feasible traces."""
    worst_miss, worst_fraction_num, worst_fraction_den = -1, -1, 1
    count_witness = ratio_witness = None
    for j in offsets:
        beta = shifted(floor, j)
        for arrivals in vectors:
            n = sum(arrivals)
            m = packet_misses(arrivals, beta, initial, deadline)
            if m > worst_miss:
                worst_miss = m
                count_witness = {"offset": j, "arrivals": arrivals, "misses": m, "count": n}
            if m * worst_fraction_den > worst_fraction_num * n:
                worst_fraction_num, worst_fraction_den = m, n
                ratio_witness = {"offset": j, "arrivals": arrivals, "misses": m, "count": n}
    assert count_witness is not None and ratio_witness is not None
    return worst_miss, count_witness, ratio_witness


def serialize(case_id, arrival_peaks, full_floor, radius, initial, edge, ran):
    """Use the original record layout on a shorter horizon."""
    def pack_header(method, domain, context):
        return HEADER.pack(b"H3L1", 1, method, domain, radius, case_id, HORIZON, T, context, 0)

    def segments(values, count, upper):
        cuts = adaptive_stops(values, count, (CUT,), upper, len(values))
        return b"".join(SLOT.pack(end, value) for end, value in bin_values(values, cuts, upper))

    edge_blob = pack_header(3, 0, MIN_COUNT) + SLOT.pack(RATE, BURST) + segments(arrival_peaks, edge - 1, True)
    ran_blob = pack_header(0, 1, initial) + segments(full_floor, ran, False)
    assert len(edge_blob) == 20 + 4 * edge and len(ran_blob) == 20 + 4 * ran
    return edge_blob, ran_blob


def unpack_profile(payload, horizon):
    profile = []
    for end, value in SLOT.iter_unpack(payload):
        assert len(profile) < end <= horizon
        profile.extend([value] * (end - len(profile)))
    assert len(profile) == horizon
    return tuple(profile)


def certify(bound_table, floor, radius, initial, deadline):
    return max(misses_bound(bound_table, shifted(floor, j), initial, deadline)[0]
               for j in range(-radius, radius + 1))


def case_rows():
    coordinates = itertools.product(range(-3, 4), (1, 2), (1, 3), (0, 1), (2, 3, 4), (0, 2), (0, 1))
    for case_id, (alignment, width, outage_length, dip, deadline, initial, radius) in enumerate(coordinates):
        burst_start = CUT + alignment
        arrivals = [2] * T
        peaks = [2] * T
        arrivals[burst_start] = peaks[burst_start] = 4
        if width == 2:
            arrivals[burst_start + 1] = 3
            peaks[burst_start + 1] = 4
        full_floor = tuple(dip if CUT <= t < CUT + outage_length else
                           5 if CUT + outage_length <= t < CUT + outage_length + 2 else 3
                           for t in range(HORIZON))
        actual_service = [s + (t % 4 == 3) for t, s in enumerate(full_floor)]
        full_arrival = envelope(tuple(peaks))
        assert accepts_arrivals(full_arrival, arrivals, MIN_COUNT)
        actual_miss = packet_misses(arrivals, actual_service, initial, deadline)
        vectors = traces(tuple(peaks))
        offsets = tuple(range(-radius, radius + 1))
        worst, count_witness, ratio_witness = exact_oracle(vectors, full_floor, offsets, initial, deadline)
        uncompressed = certify(full_arrival, full_floor, radius, initial, deadline)
        assert actual_miss <= worst <= uncompressed, case_id
        assert actual_miss * ratio_witness["count"] <= ratio_witness["misses"] * sum(arrivals)
        row = {
            "id": case_id, "alignment_slots": alignment, "burst_slots": width, "outage_slots": outage_length,
            "outage_floor": dip, "deadline_slots": deadline, "backlog": initial, "clock_radius": radius,
            "arrivals": arrivals, "peaks": peaks, "floor": full_floor, "actual_service": actual_service,
            "actual_misses": actual_miss, "eligible": sum(arrivals), "n_min": MIN_COUNT,
            "worst_misses": worst, "worst_count_witness": count_witness, "worst_ratio_witness": ratio_witness,
            "uncompressed_bound": uncompressed, "feasible_arrivals": len(vectors),
            "oracle_trace_shift_pairs": len(vectors) * len(offsets), "compact": {},
        }
        for edge, ran in SPLITS:
            e_blob, r_blob = serialize(case_id, peaks, full_floor, radius, initial, edge, ran)
            assert SLOT.unpack_from(e_blob, HEADER.size) == (RATE, BURST)
            ep = unpack_profile(e_blob[HEADER.size + SLOT.size:], T)
            service = unpack_profile(r_blob[HEADER.size:], HORIZON)
            arr = envelope(ep)
            assert all(x <= y for x, y in zip(service, full_floor, strict=True))
            assert all(arr[u][v] >= full_arrival[u][v] for u in range(T) for v in range(u + 1, T + 1))
            bound = certify(arr, service, radius, initial, deadline)
            assert uncompressed <= bound, (case_id, edge, ran, uncompressed, bound)
            row["compact"][f"{edge}/{ran}"] = {
                "bytes": len(e_blob + r_blob), "bound": bound,
                "edge_wire": e_blob.hex(), "ran_wire": r_blob.hex(),
            }
        yield row


def main():
    verify_sha("design.sha256")
    verify_sha("inputs.sha256")
    with (ROOT / "raw.jsonl").open("x", encoding="utf-8") as out:
        rows = 0
        for row in case_rows():
            out.write(json.dumps(row) + "\n")
            rows += 1
    assert rows == 672
    with (ROOT / "raw.jsonl").open("rb") as f:
        sha = hashlib.file_digest(f, "sha256").hexdigest()
    with (ROOT / "raw.sha256").open("x", encoding="utf-8") as f:
        f.write(f"{sha}  raw.jsonl\n")
    print(f"Saved {rows} coordinate evaluations. Oracle/certificate inequalities and wire checks matched.")


if __name__ == "__main__":
    main()
