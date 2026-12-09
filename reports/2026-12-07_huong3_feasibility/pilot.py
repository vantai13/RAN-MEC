"""Locked exploratory packet-queue pilot. Python standard library only."""

import argparse
import csv
import hashlib
import itertools
import json
import random
import struct
from collections import Counter, deque
from pathlib import Path


HERE = Path(__file__).resolve().parent
HEADER = struct.Struct("!4sBBIHHHHH")
BIN = struct.Struct("!HH")
METHODS = ("window", "uniform", "phase", "event", "adaptive", "full")
RAW = "raw.jsonl"


def load_json(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def digest(path):
    with path.open("rb") as source:
        return hashlib.file_digest(source, "sha256").hexdigest()


def verify_lock():
    for name, checksum in load_json("lock.json").items():
        if digest(HERE / name) != checksum:
            raise ValueError(f"Design lock mismatch: {name}")


def bin_values(values, stops, upper):
    start = 0
    choose = max if upper else min
    result = []
    for stop in stops:
        result.append((stop, choose(values[start:stop])))
        start = stop
    return result


def adaptive_stops(values, bins, events, upper, active):
    """Minimize local envelope slack over all bin cuts, using event tie breaks."""
    n = len(values)
    cost = {}
    for start in range(n):
        extreme = values[start]
        total = 0
        for end in range(start + 1, n + 1):
            if end <= active:
                value = values[end - 1]
                extreme = max(extreme, value) if upper else min(extreme, value)
                total += value
            span = max(0, min(end, active) - start)
            cost[start, end] = abs(extreme * span - total)
    states = {0: (0, 0, ())}
    for _ in range(bins):
        next_states = {}
        for end in range(1, n + 1):
            options = [
                (slack + cost[start, end], preferred - int(end in events), cuts + (end,))
                for start, (slack, preferred, cuts) in states.items()
                if start < end
            ]
            if options:
                next_states[end] = min(options)
        states = next_states
    return states[n][2]


def encode(case, domain, bins):
    context = case["min_volume"] if domain == 0 else case["backlog"]
    header = HEADER.pack(
        b"H3P0", 1, domain, case["id"], len(case["arrival_cap"]),
        case["scored"], case["deadline"], case["jitter"], context,
    )
    return (header + b"".join(BIN.pack(*item) for item in bins)).hex()


def decode(encoded, case, domain):
    payload = bytes.fromhex(encoded)
    expected = case["min_volume"] if domain == 0 else case["backlog"]
    horizon = len(case["arrival_cap"])
    if HEADER.unpack_from(payload) != (
        b"H3P0", 1, domain, case["id"], horizon, case["scored"],
        case["deadline"], case["jitter"], expected,
    ):
        raise ValueError("Wrong header")
    values = []
    for stop, value in BIN.iter_unpack(payload[HEADER.size:]):
        if not len(values) < stop <= horizon:
            raise ValueError("Invalid bin endpoint")
        values.extend([value] * (stop - len(values)))
    if len(values) != horizon:
        raise ValueError("Incomplete profile")
    return values


def shifted(values, offset):
    return [values[min(len(values) - 1, max(0, i - offset))] for i in range(len(values))]


def cohort_misses(upper, capacity, initial, scored, deadline):
    """Compute misses by cohort with beginning-of-slot arrivals and FIFO."""
    prefix = [0]
    for value in capacity:
        prefix.append(prefix[-1] + value)
    backlog = initial
    missed = 0
    for t in range(scored):
        capacity_to_deadline = prefix[t + deadline] - prefix[t]
        can_serve_cohort = max(0, capacity_to_deadline - backlog)
        missed += max(0, upper[t] - can_serve_cohort)
        backlog = max(0, backlog + upper[t] - capacity[t])
    return missed


def packet_misses(arrival, capacity, initial, scored, deadline):
    """Run FIFO explicitly. The initial cohort consumes service only."""
    due = deque([None] * initial)
    missed = 0
    for tick, service in enumerate(capacity):
        if tick < scored:
            due.extend([tick + deadline - 1] * arrival[tick])
        for _ in range(min(service, len(due))):
            expiry = due.popleft()
            missed += expiry is not None and tick > expiry
    return missed + sum(expiry is not None for expiry in due)


def design_case(index, family, load, headroom, jitter, replicate, config):
    rng = random.Random(config["seed"] + index)
    horizon, scored = config["profile_slots"], config["scored_slots"]
    entry, exit_ = config["event_edges"]
    arrival_adjustment, service_adjustment = (rng.randint(-1, 1) for _ in range(2))
    upper, lower = [], []
    for t in range(horizon):
        arrival_delta = -1 if t < entry else 3 if t < exit_ else -2
        lag = 4 if family == "lagged_service" else 0
        service_delta = 2 if t < entry + lag else 0 if t < exit_ + lag else 3
        if family == "within_phase_burst":
            arrival_delta += 5 * (19 <= t < 23) + 4 * (33 <= t < 36)
            service_delta -= 2 * (17 <= t < 22)
        if family == "steady":
            arrival_delta = int(t % 7 == 3)
            service_delta = 1 - int(t % 6 == 4)
        upper.append(max(1, load + arrival_adjustment + arrival_delta) if t < scored else 0)
        lower.append(max(1, load + headroom + service_adjustment + service_delta))

    case = {
        "id": index, "family": family, "load": load, "headroom": headroom,
        "jitter": jitter, "replicate": replicate, "scored": scored,
        "deadline": config["deadline_slots"], "backlog": rng.randint(0, 8),
        "min_volume": sum(max(0, value - 1) for value in upper),
        "arrival_cap": upper, "service_floor": lower,
    }
    bins = config["bins"]
    stops = {
        "window": (horizon,),
        "uniform": tuple(horizon * i // bins for i in range(1, bins + 1)),
        "phase": (*config["event_edges"], horizon),
        "event": (*config["event_edges"], horizon),
        "full": tuple(range(1, horizon + 1)),
    }
    messages = {}
    for method in METHODS:
        messages[method] = []
        for domain, values in enumerate((upper, lower)):
            active = scored if domain == 0 else horizon
            edges = stops.get(method)
            if method == "adaptive":
                edges = adaptive_stops(values, bins, config["event_edges"], domain == 0, active)
            messages[method].append(encode(case, domain, bin_values(values, edges, domain == 0)))
    case["messages"] = messages
    case["shift"] = rng.randint(-jitter, jitter)
    case["arrivals"] = [max(0, value - rng.randint(0, 1)) for value in upper]
    nominal_service = [value + rng.randint(0, 1) for value in lower]
    case["service"] = shifted(nominal_service, case["shift"])
    return case


def generate(config):
    cells = itertools.product(
        config["families"], config["load_packets_per_slot"], config["headroom_packets_per_slot"],
        config["clock_uncertainty_slots"], range(config["replicates"]),
    )
    with (HERE / RAW).open("x", encoding="utf-8") as dest:
        for index, factors in enumerate(cells):
            dest.write(json.dumps(design_case(index, *factors, config), separators=(",", ":")) + "\n")
    checksum = digest(HERE / RAW)
    with (HERE / "raw.sha256").open("x", encoding="ascii") as manifest:
        manifest.write(f"{checksum}  {RAW}\n")
    print(f"Wrote {index + 1} raw rows, SHA-256 {checksum}")


def approve(misses, volume, limit):
    num, den = limit
    return volume > 0 and misses * den <= volume * num


def evaluate(case, config):
    a, s = case["arrivals"], case["service"]
    a_cap, s_floor = case["arrival_cap"], case["service_floor"]
    shift = case["shift"]
    scored, deadline, initial = (case[v] for v in ("scored", "deadline", "backlog"))
    assert abs(shift) <= case["jitter"]
    assert all(real <= cap for real, cap in zip(a, a_cap))
    assert all(real >= low for real, low in zip(s, shifted(s_floor, shift)))
    volume = sum(a[:scored])
    assert volume >= case["min_volume"] > 0
    misses = packet_misses(a, s, initial, scored, deadline)
    assert cohort_misses(a, s, initial, scored, deadline) == misses
    good = approve(misses, volume, config["max_loss_fraction"])
    result = {"id": case["id"], "volume": volume, "misses": misses, "safe": int(good)}
    for method, (edge, radio) in case["messages"].items():
        upper, low = decode(edge, case, 0), decode(radio, case, 1)
        assert all(u >= cap for u, cap in zip(upper, a_cap))
        assert all(l <= floor for l, floor in zip(low, s_floor))
        bound = max(
            cohort_misses(upper, shifted(low, delta), initial, scored, deadline)
            for delta in range(-case["jitter"], case["jitter"] + 1)
        )
        assert bound >= misses
        length = (len(edge) + len(radio)) // 2
        expected_bins = 1 if method == "window" else len(a) if method == "full" else config["bins"]
        assert length == 2 * (HEADER.size + expected_bins * BIN.size)
        result[f"{method}_bytes"] = length
        result[f"{method}_bound"] = bound
        result[f"{method}_approve"] = int(approve(bound, case["min_volume"], config["max_loss_fraction"]))
    assert case["messages"]["phase"] == case["messages"]["event"]
    assert all(result["full_bound"] <= result[f"{method}_bound"] for method in METHODS)
    return result


def score(config):
    if (HERE / "raw.sha256").read_text().split()[0] != digest(HERE / RAW):
        raise ValueError("Raw checksum mismatch")
    design = list(itertools.product(
        config["families"], config["load_packets_per_slot"], config["headroom_packets_per_slot"],
        config["clock_uncertainty_slots"], range(config["replicates"]),
    ))
    panel = []
    aggregates = {}
    for index, serialized in enumerate((HERE / RAW).read_text(encoding="utf-8").splitlines()):
        case = json.loads(serialized)
        assert case["id"] == index
        assert tuple(case[key] for key in ("family", "load", "headroom", "jitter", "replicate")) == design[index]
        row = evaluate(case, config)
        row.update((key, case[key]) for key in ("family", "load", "headroom", "jitter", "replicate"))
        panel.append(row)
        for group in (
            "all", case["family"], f"jitter={case['jitter']}",
            f"load={case['load']}", f"headroom={case['headroom']}",
            f"{case['family']}/jitter={case['jitter']}",
        ):
            for method in METHODS:
                metrics = aggregates.setdefault((group, method), Counter())
                accepted = row[f"{method}_approve"]
                safe = row["safe"]
                metrics["n"] += 1
                metrics["safe"] += safe
                metrics["unsafe"] += 1 - safe
                metrics["true_approvals"] += accepted * safe
                metrics["false_approvals"] += accepted * (1 - safe)
                metrics["uncertain"] += 1 - accepted
                metrics["bytes"] = row[f"{method}_bytes"]
                metrics["gap_excess_misses"] += row[f"{method}_bound"] - row["misses"]
    assert len(panel) == len(design)
    assert len(panel) > 0

    def safe_percent(metrics):
        return 100 * metrics["true_approvals"] / metrics["safe"] if metrics["safe"] else None

    totals = {method: dict(aggregates["all", method]) for method in METHODS}
    delta = safe_percent(totals["phase"]) - safe_percent(totals["adaptive"]) if totals["phase"]["safe"] else None
    false = totals["phase"]["false_approvals"] + totals["adaptive"]["false_approvals"]
    if not totals["phase"]["safe"] or not totals["phase"]["unsafe"]:
        verdict = "NOT_EVALUABLE"
    elif delta >= config["min_gain_percentage_points"] and false == 0:
        verdict = "SYNTHETIC_SIGNAL"
    else:
        verdict = "BELOW_SCREEN"
    paired = {
        method: dict(Counter(
            f"phase_{row['phase_approve']}_other_{row[f'{method}_approve']}"
            for row in panel if row["safe"]
        )) for method in METHODS if method != "phase"
    }
    summary = {
        "n": len(panel), "verdict": verdict, "phase_minus_adaptive_pp": delta,
        "totals": totals, "paired_safe": paired,
        "groups": [
            {"group": group, "method": method, **metrics,
             "safe_approval_pct": safe_percent(metrics)}
            for (group, method), metrics in aggregates.items()
        ],
    }
    with (HERE / "decisions.csv").open("x", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(panel[0]))
        writer.writeheader()
        writer.writerows(panel)
    with (HERE / "metrics.json").open("x", encoding="utf-8") as file:
        json.dump(summary, file, indent=2)
        file.write("\n")
    print(json.dumps({k: v for k, v in summary.items() if k != "groups"}, indent=2))


def selfcheck(config):
    hand_cases = [
        ([6, 0], [2, 6], 0, 1, 4),
        ([6, 0], [6, 2], 0, 1, 0),
        ([3, 0], [4, 1], 2, 1, 1),
        ([3, 0], [1, 2], 0, 2, 0),
        ([0, 4, 0], [4, 1, 3], 0, 2, 0),
        ([0, 0], [0, 0], 3, 2, 0),
    ]
    for a, s, q, d, expected in hand_cases:
        n = len(a) - d + 1
        assert packet_misses(a, s, q, n, d) == expected
        assert cohort_misses(a, s, q, n, d) == expected
    assert shifted([2, 5, 1], 1) == [2, 2, 5]
    assert shifted([2, 5, 1], -1) == [5, 1, 1]
    assert adaptive_stops([0, 1, 8, 8], 2, (), True, 4) == (2, 4)
    assert adaptive_stops([2, 2, 9, 9], 2, (), False, 4) == (2, 4)
    assert adaptive_stops([1, 1, 1, 1], 2, (3,), True, 4) == (3, 4)
    assert not approve(0, 0, (1, 20))
    assert approve(1, 20, (1, 20))
    assert not approve(1, 19, (1, 20))
    sample = {
        "id": 65000, "min_volume": 3, "backlog": 2, "arrival_cap": [3, 2, 0],
        "scored": 2, "deadline": 2, "jitter": 1,
    }
    wire = encode(sample, 0, [(1, 3), (3, 2)])
    assert len(bytes.fromhex(wire)) == 28
    assert decode(wire, sample, 0) == [3, 2, 2]
    rng = random.Random(config["seed"] - 1)
    for _ in range(512):
        upper = [rng.randint(0, 6) for _ in range(12)]
        lower = [rng.randint(0, 6) for _ in range(12)]
        arrival = [rng.randint(0, x) for x in upper]
        service = [rng.randint(x, 8) for x in lower]
        initial, deadline = rng.randint(0, 5), rng.randint(1, 4)
        observed = packet_misses(arrival, service, initial, 8, deadline)
        assert cohort_misses(arrival, service, initial, 8, deadline) == observed
        assert cohort_misses(upper, lower, initial, 8, deadline) >= observed
    print("PASS: six hand cases, two shift edges, three DP checks, three SLO checks, wire round-trip, 512 paired FIFO controls")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("step", choices=("selfcheck", "generate", "score"))
    args = parser.parse_args()
    verify_lock()
    globals()[args.step](load_json("config.json"))
