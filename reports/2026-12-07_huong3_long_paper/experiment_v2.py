"""Exploration and frozen synthetic validation for the RAN–MEC interface."""

import csv
import hashlib
import itertools
import json
import random
import struct
import sys
from collections import Counter
from pathlib import Path


HERE = Path(__file__).resolve().parent
PILOT = HERE.parent / "2026-12-07_huong3_feasibility" / "pilot.py"
sys.path.insert(0, str(PILOT.parent))
from pilot import adaptive_stops, bin_values, cohort_misses, packet_misses, shifted


HEADER = struct.Struct("!4sBBBBIHHHH")
SLOT = struct.Struct("!HH")
SEGMENT = struct.Struct("!BBH")
ENCODERS = ("slot", "segment", "bucket", "hybrid", "hybrid_segment")
ARMS = (*ENCODERS, "hybrid_no_pack", "hybrid_pointwise", "hybrid_segment_no_pack", "full")
BUDGETS = (64, 80, 96)
SCORED = 48
HORIZON = 60
DEADLINES = (4, 8, 12)
FAMILIES = ("aligned", "short_burst", "service_lag", "oscillation")


def write_new(path, content):
    with path.open("x", encoding="utf-8") as file:
        file.write(content)


def sha(path):
    with path.open("rb") as file:
        return hashlib.file_digest(file, "sha256").hexdigest()


def prefix(values):
    return [0, *itertools.accumulate(values)]


def interval_matrix(n, fun):
    return [[fun(u, v) if u < v else 0 for v in range(n + 1)] for u in range(n)]


def raw_arrival_envelope(a, r, b):
    sums = prefix(a)
    return interval_matrix(len(a), lambda u, v: min(sums[v] - sums[u], r * (v - u) + b))


def close_intervals(envelope):
    """Apply all forward interval partitions to the uncompressed contract."""
    n = len(envelope)
    result = [row.copy() for row in envelope]
    for u in range(n - 1, -1, -1):
        for v in range(u + 2, n + 1):
            result[u][v] = min(result[u][v], min(
                envelope[u][mid] + result[mid][v] for mid in range(u + 1, v)
            ))
    return result


def make_case(index, family, load, margin, jitter, rep, split):
    """The declared profiles and contract are constructed before realization."""
    seed = {"explore": 71620261, "holdout": 71620262}[split]
    rng = random.Random(seed + index)
    first, second = (12, 28) if split == "explore" else (rng.randrange(8, 17), rng.randrange(25, 35))
    phase = (first, second)
    rate = load + rng.choice((-1, 0, 1))
    burst = rng.choice((6, 12, 24, 48)) if split == "explore" else rng.choice((4, 10, 18, 36, 64))
    lag = rng.randint(3, 6) if family == "service_lag" else 0
    upper, minimum_service, required = [], [], []
    for t in range(HORIZON):
        delta = 0 if t < first else 6 if t < second else -2
        service_delta = 2 if t < first + lag else -1 if t < second + lag else 3
        if family == "short_burst":
            delta += 7 * (first + 3 <= t < first + 7) + 6 * (second + 3 <= t < second + 7)
            service_delta -= 3 * (first + 4 <= t < first + 8)
        if family == "oscillation":
            delta = 0 if t % 7 < 4 else 6
            service_delta = 2 if (t + 1) % 5 < 3 else 0
        if split == "holdout":
            service_delta += rng.choice((-1, 0, 0, 1))
        if t < SCORED:
            ceiling = max(1, load + delta)
            upper.append(ceiling)
            required.append(max(1, min(ceiling, rate) - 1))
        minimum_service.append(max(1, load + margin + service_delta))
    backlog = rng.randrange(9)
    tokens = burst
    actual = []
    for t, ceiling in enumerate(upper):
        tokens = min(rate + burst, tokens + rate)
        demand = max(required[t], ceiling - rng.randrange(4))
        admitted = min(tokens, demand)
        assert admitted >= required[t]
        actual.append(admitted)
        tokens -= admitted
    offset = rng.randint(-jitter, jitter)
    service = shifted([floor + rng.randrange(2) for floor in minimum_service], offset)
    return {
        "id": index, "family": family, "load": load, "margin": margin, "jitter": jitter,
        "rep": rep, "phase": list(phase), "rate": rate, "burst": burst, "cap": upper,
        "floor": minimum_service, "floor_volume": sum(required), "backlog": backlog,
        "arrivals": actual, "service": service, "offset": offset,
    }


def encode_header(case, method, domain):
    context = case["floor_volume"] if domain == 0 else case["backlog"]
    return HEADER.pack(b"H3L1", 1, method, domain, case["jitter"], case["id"], HORIZON, SCORED, context, 0)


def make_wire(case, k, contracted):
    cap, floor = case["cap"], case["floor"]
    phase = case["phase"]
    arrival_stops = adaptive_stops(cap, k, phase, True, SCORED)
    radio_stops = adaptive_stops(floor, k, phase, False, HORIZON)

    def slot_payload(values, stops, is_arrival):
        return b"".join(SLOT.pack(*item) for item in bin_values(values, stops, is_arrival))

    radio = encode_header(case, 0, 1) + slot_payload(floor, radio_stops, False)
    payloads = [slot_payload(cap, arrival_stops, True)]
    def segment_payload(stops):
        start = 0
        pieces = []
        for stop, peak in bin_values(cap, stops, True):
            total = contracted[start][stop]
            pieces.append(SEGMENT.pack(stop, peak, total))
            start = stop
        return b"".join(pieces)

    payloads.append(segment_payload(arrival_stops))
    r, b = case["rate"], case["burst"]
    by_length = [0] + [max(contracted[u][u + length] for u in range(SCORED - length + 1))
                       for length in range(1, SCORED + 1)]
    # Include the enforceable line and compare against more affine supports.
    slopes = [r] + [round(i * max(cap) / (k - 1)) for i in range(k - 1)]
    affine = [(rate, max(0, max(total - rate * n for n, total in enumerate(by_length))))
              for rate in slopes]
    payloads.append(b"".join(SLOT.pack(*line) for line in affine))
    hybrid_stops = adaptive_stops(cap, k - 1, phase, True, SCORED)
    payloads.append(SLOT.pack(r, b) + slot_payload(cap, hybrid_stops, True))
    payloads.append(SLOT.pack(r, b) + segment_payload(hybrid_stops))
    return {
        "ran": radio.hex(),
        "edge": {name: (encode_header(case, i, 0) + payload).hex()
                 for i, (name, payload) in enumerate(zip(ENCODERS, payloads, strict=True))},
    }


def check_header(message, case, method, domain):
    header = encode_header(case, method, domain)
    if not message.startswith(header):
        raise ValueError("Wire header mismatch")
    return message[HEADER.size:]


def expand(pieces, horizon):
    result = []
    for stop, value in pieces:
        if not len(result) < stop <= horizon:
            raise ValueError("Invalid section boundary")
        result.extend([value] * (stop - len(result)))
    if len(result) != horizon:
        raise ValueError("Incomplete profile")
    return result


def decode_wire(case, encoded):
    capacity = expand(SLOT.iter_unpack(check_header(bytes.fromhex(encoded["ran"]), case, 0, 1)), HORIZON)
    matrix = {}
    for i, method in enumerate(ENCODERS):
        payload = check_header(bytes.fromhex(encoded["edge"][method]), case, i, 0)
        if method == "bucket":
            lines = list(SLOT.iter_unpack(payload))
            matrix[method] = interval_matrix(SCORED, lambda u, v: min(r * (v - u) + b for r, b in lines))
            continue
        if method in ("segment", "hybrid_segment"):
            rate, burst = SLOT.unpack_from(payload) if method == "hybrid_segment" else (0, 65535)
            part = payload[SLOT.size:] if method == "hybrid_segment" else payload
            pieces = list(SEGMENT.iter_unpack(part))
            expand([(end, peak) for end, peak, _ in pieces], SCORED)
            starts = [0, *(stop for stop, _, _ in pieces[:-1])]
            matrix[method] = interval_matrix(SCORED, lambda u, v: min(
                rate * (v - u) + burst,
                sum(min(peak * max(0, min(v, stop) - max(u, start)), total)
                    for start, (stop, peak, total) in zip(starts, pieces)),
            ))
            continue
        r, b = SLOT.unpack_from(payload) if method == "hybrid" else (0, 65535)
        piece_payload = payload[SLOT.size:] if method == "hybrid" else payload
        cap = expand(SLOT.iter_unpack(piece_payload), SCORED)
        matrix[method] = raw_arrival_envelope(cap, r, b)
        if method == "hybrid":
            matrix["hybrid_pointwise"] = raw_arrival_envelope([min(p, r + b) for p in cap], 0, 65535)
    matrix = {name: close_intervals(values) for name, values in matrix.items()}
    matrix["hybrid_no_pack"] = matrix["hybrid"]
    matrix["hybrid_segment_no_pack"] = matrix["hybrid_segment"]
    return capacity, matrix


def misses_bound(envelope, capacity, initial, deadline):
    """Bound per-cohort losses and minimize their aggregate over partitions."""
    n = len(envelope)
    service = prefix(capacity)
    if len(capacity) < n + deadline - 1:
        raise ValueError("Service horizon does not cover every deadline")
    miss_cap = []
    for t in range(n):
        v = t + 1
        queued = max(
            initial + envelope[0][v] - service[t],
            max(envelope[u][v] - service[t] + service[u] for u in range(t + 1)),
        )
        served_by_due = service[t + deadline] - service[t]
        miss_cap.append(min(envelope[t][v], max(0, queued - served_by_due)))
    total = prefix(miss_cap)
    best = [0]
    for v in range(1, n + 1):
        best.append(min(best[u] + min(envelope[u][v], total[v] - total[u]) for u in range(v)))
    return best[-1], total[-1]


def score_case(case, wire, contracted):
    nmin = case["floor_volume"]
    volume = sum(case["arrivals"])
    observed_service = case["service"]
    assert nmin <= volume and abs(case["offset"]) <= case["jitter"]
    assert all(x >= s for x, s in zip(observed_service, shifted(case["floor"], case["offset"])))
    arrival_prefix = prefix(case["arrivals"])
    for u in range(SCORED):
        assert all(arrival_prefix[v] - arrival_prefix[u] <= contracted[u][v] for v in range(u + 1, SCORED + 1))
    truth = {
        deadline: packet_misses(case["arrivals"], observed_service, case["backlog"], SCORED, deadline)
        for deadline in DEADLINES
    }
    for d, observed in truth.items():
        assert observed == cohort_misses(case["arrivals"], observed_service, case["backlog"], SCORED, d)
    full_envelope = close_intervals(contracted)
    rows = []
    exact = [shifted(case["floor"], delta) for delta in range(-case["jitter"], case["jitter"] + 1)]
    references = {
        d: max(misses_bound(full_envelope, s, case["backlog"], d)[0] for s in exact)
        for d in DEADLINES
    }
    for budget, message in wire.items():
        low, matrices = decode_wire(case, message)
        assert all(len(bytes.fromhex(e + message["ran"])) == budget for e in message["edge"].values())
        assert all(a <= b for a, b in zip(low, case["floor"]))
        matrices["full"] = contracted
        for method in ENCODERS:
            mat = matrices[method]
            assert all(mat[u][v] >= full_envelope[u][v] for u in range(SCORED) for v in range(u + 1, SCORED + 1))
        shifts = range(-case["jitter"], case["jitter"] + 1)
        normal = [shifted(low, delta) for delta in shifts]
        for d, actual in truth.items():
            reference = references[d]
            bounds = {}
            for name in ARMS:
                if name == "full":
                    bound = reference
                else:
                    component = 1 if name.endswith("_no_pack") else 0
                    if name.endswith("_no_pack"):
                        bound = bounds[name.removesuffix("_no_pack")][component]
                    else:
                        both = [misses_bound(matrices[name], s, case["backlog"], d) for s in normal]
                        bounds[name] = tuple(map(max, zip(*both)))
                        bound = bounds[name][component]
                assert bound >= actual and bound >= reference, (case["id"], name, d, bound, actual, reference)
                rows.append({
                    "id": case["id"], "family": case["family"], "load": case["load"], "margin": case["margin"],
                    "jitter": case["jitter"], "burst": case["burst"], "deadline": d,
                    "budget": budget, "method": name, "volume": volume, "floor_volume": nmin,
                    "truth_miss": actual, "bound_miss": bound,
                    "safe": int(actual * 20 <= volume), "approve": int(bound * 20 <= nmin),
                })
    return rows


def run(split):
    if split == "holdout":
        lock = json.loads((HERE / "holdout.lock.json").read_text())
        for name, checksum in lock.items():
            if sha(HERE / name) != checksum:
                raise ValueError(f"Invalid holdout lock: {name}")
    cases = itertools.product(
        FAMILIES, (5, 8, 11), (-1, 0, 2), (0, 1, 3), range(3 if split == "explore" else 6)
    )
    raw = HERE / (f"{split}_v2.jsonl" if split == "explore" else f"{split}.jsonl")
    with raw.open("x", encoding="utf-8") as file:
        for index, factors in enumerate(cases):
            case = make_case(index, *factors, split)
            envelope = raw_arrival_envelope(case["cap"], case["rate"], case["burst"])
            wire = {b: make_wire(case, (b - 2 * HEADER.size) // (2 * SLOT.size), envelope) for b in BUDGETS}
            rows = score_case(case, wire, envelope)
            file.write(json.dumps({"case": case, "wire": wire, "scores": rows}, separators=(",", ":")) + "\n")
    write_new(raw.with_suffix(".sha256"), sha(raw) + "  " + raw.name + "\n")
    print(f"{split}: {index + 1} cases, {sha(raw)}")


def summarize(split):
    raw = HERE / (f"{split}_v2.jsonl" if split == "explore" else f"{split}.jsonl")
    tag = raw.stem
    if sha(raw) != raw.with_suffix(".sha256").read_text().split()[0]:
        raise ValueError("Raw verification failed")
    groups, all_rows = {}, []
    for line in raw.open(encoding="utf-8"):
        entry = json.loads(line)
        assert entry["case"]["id"] == len(all_rows) // (len(BUDGETS) * len(DEADLINES) * len(ARMS))
        for row in entry["scores"]:
            all_rows.append(row)
            for group in ("all", row["family"], f"jitter_{row['jitter']}", f"margin_{row['margin']}"):
                key = group, row["budget"], row["deadline"], row["method"]
                metrics = groups.setdefault(key, Counter())
                metrics["safe"] += row["safe"]
                metrics["unsafe"] += 1 - row["safe"]
                metrics["true_approve"] += row["safe"] * row["approve"]
                metrics["false_approve"] += (1 - row["safe"]) * row["approve"]
                metrics["miss_gap_total"] += row["bound_miss"] - row["truth_miss"]
    totals = [
        {"group": g, "budget": b, "deadline": d, "method": m, **counts,
         "approval_percent": 100 * counts["true_approve"] / counts["safe"] if counts["safe"] else None}
        for (g, b, d, m), counts in sorted(groups.items())
    ]
    primary = [x for x in totals if x["group"] == "all" and x["deadline"] == 8 and x["budget"] == 64]
    with (HERE / f"{tag}_scores.csv").open("x", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(all_rows[0]))
        writer.writeheader()
        writer.writerows(all_rows)
    write_new(HERE / f"{tag}_summary.json", json.dumps(totals, indent=2) + "\n")
    print(json.dumps(primary, indent=2))


def selfcheck():
    assert HEADER.size == 20 and SLOT.size == SEGMENT.size == 4
    controls = 0
    rng = random.Random(17)
    for _ in range(60):
        n = 4
        cap = [rng.randrange(1, 4) for _ in range(n)]
        capacity = [rng.randrange(5) for _ in range(n + 2)]
        initial, rate, burst = (rng.randrange(1, 4) for _ in range(3))
        env = raw_arrival_envelope(cap, rate, burst)
        for d in (1, 2, 3):
            closed = close_intervals(env)
            bound, unaggregated = misses_bound(closed, capacity, initial, d)
            assert bound <= misses_bound(env, capacity, initial, d)[0]
            assert bound <= unaggregated
            for arrival in itertools.product(*(range(c + 1) for c in cap)):
                if all(sum(arrival[u:v]) <= env[u][v] for u in range(n) for v in range(u + 1, n + 1)):
                    assert packet_misses(arrival, capacity, initial, n, d) <= bound
                    controls += 1
    q = misses_bound(raw_arrival_envelope([6, 0], 0, 6), [2, 6], 0, 1)
    assert q == (4, 4)
    print(f"PASS {controls} small FIFO schedules after exhaustive feasible-arrival enumeration")


if __name__ == "__main__":
    command, *params = sys.argv[1:]
    if command == "selfcheck":
        selfcheck()
    elif command == "run":
        run(*params)
    elif command == "summarize":
        summarize(*params)
    else:
        raise ValueError("Use selfcheck, run SPLIT or summarize SPLIT")
