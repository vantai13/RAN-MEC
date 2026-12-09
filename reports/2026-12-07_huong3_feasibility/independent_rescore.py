"""Independent raw-only FIFO audit for Doan Van Tai, 2026-12-07, H3 pilot brief."""

import argparse
import csv
from collections import Counter, deque
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path
from struct import Struct


ROOT = Path(__file__).resolve().parent
HEADER = Struct("!4sBBIHHHHH")
BIN = Struct("!HH")
CODECS = ("window", "uniform", "phase", "event", "adaptive", "full")


def export(report):
    path = ROOT / "independent_rescore.json"
    path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")


def decode(hex_message, case, expected_domain):
    message = bytes.fromhex(hex_message)
    assert (len(message) - HEADER.size) % BIN.size == 0
    magic, version, domain, case_id, slots, scored, deadline, jitter, extra = (
        HEADER.unpack_from(message)
    )
    assert (magic, version) == (b"H3P0", 1)
    assert (domain, case_id) == (expected_domain, case["id"])
    assert slots == len(case["arrival_cap"]) == len(case["service_floor"])
    assert (scored, deadline, jitter) == tuple(
        case[key] for key in ("scored", "deadline", "jitter")
    )
    assert extra == case["min_volume" if domain == 0 else "backlog"]
    ends = []
    values = []
    previous_end = 0
    for end, value in BIN.iter_unpack(message[HEADER.size:]):
        assert previous_end < end <= slots
        values.extend([value] * (end - previous_end))
        ends.append(end)
        previous_end = end
    assert previous_end == slots
    return tuple(values), tuple(ends), len(message)


def shifted_floor(floor, shift):
    return [floor[min(len(floor) - 1, max(0, t - shift))] for t in range(len(floor))]


def explicit_fifo(arrivals, service, backlog, scored, deadline):
    queue = deque([None] * backlog)
    missed = 0
    for slot, (arrived, available) in enumerate(zip(arrivals, service, strict=True)):
        queue.extend([slot] * arrived)
        for _ in range(min(available, len(queue))):
            start = queue.popleft()
            if start is not None and start < scored and slot >= start + deadline:
                missed += 1
    return missed + sum(start is not None and start < scored for start in queue)


def count_by_cohort(arrivals, service, backlog, scored, deadline):
    queued = backlog
    cumulative = [0]
    for available in service:
        cumulative.append(cumulative[-1] + available)
    misses = 0
    for t, arrived in enumerate(arrivals[:scored]):
        service_by_deadline = cumulative[min(t + deadline, len(service))] - cumulative[t]
        served_from_cohort = min(arrived, max(0, service_by_deadline - queued))
        misses += arrived - served_from_cohort
        queued = max(0, queued + arrived - service[t])
    return misses


@lru_cache(maxsize=None)
def best_adaptive_partition(profile, upper, event_edges, bins, cost_slots):
    slots = len(profile)
    costs = {}
    for start in range(slots):
        for end in range(start + 1, slots + 1):
            values = profile[start:end]
            extreme = max(values) if upper else min(values)
            costs[start, end] = sum(abs(extreme - x) for x in profile[start:min(end, cost_slots)])
    candidates = (
        (sum(costs[start, end] for start, end in zip((0,) + edges, edges + (slots,))),
         -sum(edge in event_edges for edge in edges), edges)
        for edges in combinations(range(1, slots), bins - 1)
    )
    return min(candidates)[2] + (slots,)


def expected_partition(codec, profile, config):
    slots = len(profile)
    edges = tuple(config["event_edges"])
    bins = config["bins"]
    if codec == "window":
        return (slots,)
    if codec == "uniform":
        assert slots % bins == 0
        return tuple(range(slots // bins, slots + 1, slots // bins))
    if codec in ("phase", "event"):
        return edges + (slots,)
    if codec == "full":
        return tuple(range(1, slots + 1))
    raise ValueError(f"Unknown fixed partition {codec}")


def envelope(profile, ends, upper):
    choose = max if upper else min
    return tuple(
        value
        for start, end in zip((0,) + ends, ends)
        for value in (choose(profile[start:end]),) * (end - start)
    )


def audit_compression(values, ends, profile, upper):
    choose = max if upper else min
    start = 0
    for end in ends:
        assert values[start:end] == (choose(profile[start:end]),) * (end - start)
        start = end


def audit_case(case, config):
    scored = case["scored"]
    deadline = case["deadline"]
    jitter = case["jitter"]
    backlog = case["backlog"]
    volume = case["min_volume"]
    cap = case["arrival_cap"]
    floor = case["service_floor"]
    arrivals = case["arrivals"]
    service = case["service"]
    numerator, denominator = config["max_loss_fraction"]
    assert deadline == config["deadline_slots"]
    assert scored == config["scored_slots"]
    assert len(cap) == len(floor) == len(arrivals) == len(service) == config["profile_slots"]
    assert scored + deadline - 1 <= len(service)
    assert -jitter <= case["shift"] <= jitter
    total = sum(arrivals[:scored])
    assert 0 < volume <= total
    assert all(0 <= actual <= upper for actual, upper in zip(arrivals, cap))
    assert all(0 <= lower <= actual for lower, actual in zip(
        shifted_floor(floor, case["shift"]), service
    ))
    misses = explicit_fifo(arrivals, service, backlog, scored, deadline)
    assert misses == count_by_cohort(arrivals, service, backlog, scored, deadline)
    safe = denominator * misses <= numerator * total
    assert set(case["messages"]) == set(CODECS)
    assert case["messages"]["phase"] == case["messages"]["event"]
    measurements = {}
    adaptive_partition = {}
    adaptive_full_arrival = {}
    for codec in CODECS:
        arrival_hex, service_hex = case["messages"][codec]
        upper, arrival_ends, arrival_bytes = decode(arrival_hex, case, 0)
        lower, service_ends, service_bytes = decode(service_hex, case, 1)
        if codec == "adaptive":
            common = tuple(config["event_edges"]), config["bins"]
            adaptive_partition = {
                "arrival_wire_ends": arrival_ends,
                "arrival_full_profile_optimum": best_adaptive_partition(
                    tuple(cap), True, *common, len(cap)
                ),
                "arrival_scored_slots_optimum": best_adaptive_partition(
                    tuple(cap), True, *common, scored
                ),
                "service_wire_ends": service_ends,
                "service_full_profile_optimum": best_adaptive_partition(
                    tuple(floor), False, *common, len(floor)
                ),
            }
        else:
            assert arrival_ends == expected_partition(codec, cap, config)
            assert service_ends == expected_partition(codec, floor, config)
        audit_compression(upper, arrival_ends, cap, True)
        audit_compression(lower, service_ends, floor, False)
        total_bytes = arrival_bytes + service_bytes
        expected_bytes = 48 if codec == "window" else 520 if codec == "full" else 64
        assert total_bytes == expected_bytes
        per_shift = []
        for shift in range(-jitter, jitter + 1):
            shifted = shifted_floor(lower, shift)
            audited_misses = explicit_fifo(upper, shifted, backlog, scored, deadline)
            assert audited_misses == count_by_cohort(upper, shifted, backlog, scored, deadline)
            per_shift.append(audited_misses)
        bound = max(per_shift)
        assert bound >= misses
        approve = denominator * bound <= numerator * volume
        measurements[codec] = {
            "bound_misses": bound, "bytes": total_bytes, "approve": approve
        }
        if codec == "adaptive":
            alt_upper = envelope(cap, adaptive_partition["arrival_full_profile_optimum"], True)
            alt_bound = max(
                explicit_fifo(alt_upper, shifted_floor(lower, shift), backlog, scored, deadline)
                for shift in range(-jitter, jitter + 1)
            )
            assert alt_bound >= misses
            alt_approve = denominator * alt_bound <= numerator * volume
            assert not alt_approve or safe
            adaptive_full_arrival = {"bound_misses": alt_bound, "approve": alt_approve}
    assert measurements["phase"] == measurements["event"]
    full = measurements["full"]["bound_misses"]
    assert all(full <= entry["bound_misses"] for entry in measurements.values())
    assert not any(entry["approve"] for entry in measurements.values()) or safe
    return {
        **{key: case[key] for key in ("id", "family", "load", "headroom", "jitter", "replicate")},
        "actual_misses": misses, "actual_volume": total, "safe": safe,
        "min_volume": volume, "codec": measurements, "adaptive_partition": adaptive_partition,
        "adaptive_full_arrival_posthoc": adaptive_full_arrival,
    }


def tally(rows):
    counts = Counter()
    for row in rows:
        counts["cases"] += 1
        counts["safe"] += row["safe"]
        counts["unsafe"] += not row["safe"]
        for codec, entry in row["codec"].items():
            counts[codec + ".true_approvals"] += entry["approve"] and row["safe"]
            counts[codec + ".false_approvals"] += entry["approve"] and not row["safe"]
            counts[codec + ".abstentions"] += not entry["approve"]
    return dict(counts)


def compare_locked_csv():
    report = json.loads((ROOT / "independent_rescore.json").read_text())
    assert report["raw_sha256"] == sha256((ROOT / "raw.jsonl").read_bytes()).hexdigest()
    decisions_path = ROOT / "decisions.csv"
    with decisions_path.open(newline="") as fp:
        csv_rows = list(csv.DictReader(fp))
    raw_rows = report["cases"]
    assert len(csv_rows) == len(raw_rows)
    mismatch = []
    checked = 0
    for summary, scored in zip(raw_rows, csv_rows, strict=True):
        expected = {
            "id": summary["id"],
            "volume": summary["actual_volume"],
            "misses": summary["actual_misses"],
            "safe": int(summary["safe"]),
            **{k: summary[k] for k in ("family", "load", "headroom", "jitter", "replicate")},
        }
        for name, evaluation in summary["codec"].items():
            expected[name + "_bytes"] = evaluation["bytes"]
            expected[name + "_bound"] = evaluation["bound_misses"]
            expected[name + "_approve"] = int(evaluation["approve"])
        assert set(expected) == set(scored)
        for field, value in expected.items():
            checked += 1
            if str(value) != scored[field]:
                mismatch.append({
                    "id": summary["id"], "field": field,
                    "independent": value, "scored": scored[field],
                })
    report["decisions_comparison"] = {
        "decisions_sha256": sha256(decisions_path.read_bytes()).hexdigest(),
        "rows": len(raw_rows), "field_checks": checked,
        "mismatches": mismatch, "status": "MATCH" if not mismatch else "MISMATCH",
    }
    export(report)
    print(json.dumps(report["decisions_comparison"], indent=2))
    if mismatch:
        raise SystemExit(1)


def rescore_locked_raw():
    config = json.loads((ROOT / "config.json").read_text())
    assert config["max_loss_fraction"] == [1, 20]
    raw_path = ROOT / "raw.jsonl"
    actual_sha256 = sha256(raw_path.read_bytes()).hexdigest()
    assert actual_sha256 == (ROOT / "raw.sha256").read_text().split()[0]
    lock = json.loads((ROOT / "lock.json").read_text())
    assert all(sha256((ROOT / file).read_bytes()).hexdigest() == digest
               for file, digest in lock.items())
    with raw_path.open() as fp:
        rows = [audit_case(json.loads(line), config) for line in fp]
    keys = ("family", "load", "headroom", "jitter", "replicate")
    expected = set(product(config["families"], config["load_packets_per_slot"],
                           config["headroom_packets_per_slot"],
                           config["clock_uncertainty_slots"], range(config["replicates"])))
    assert {tuple(row[key] for key in keys) for row in rows} == expected
    assert [row["id"] for row in rows] == list(range(len(expected)))
    details = [row["adaptive_partition"] for row in rows]
    partition_diagnostics = {
        "arrival_full_profile_mismatches": sum(
            d["arrival_wire_ends"] != d["arrival_full_profile_optimum"] for d in details
        ),
        "arrival_scored_slots_mismatches": sum(
            d["arrival_wire_ends"] != d["arrival_scored_slots_optimum"] for d in details
        ),
        "service_full_profile_mismatches": sum(
            d["service_wire_ends"] != d["service_full_profile_optimum"] for d in details
        ),
    }
    full_arrival_sensitivity = {
        "role": "Post-hoc offline sensitivity on locked raw profiles, no new truth.",
        "adaptive_with_60_slot_arrival_objective_true_approvals": sum(
            r["adaptive_full_arrival_posthoc"]["approve"] and r["safe"] for r in rows
        ),
        "primary_adaptive_true_approvals": sum(
            r["codec"]["adaptive"]["approve"] and r["safe"] for r in rows
        ),
        "phase_true_approvals": sum(r["codec"]["phase"]["approve"] and r["safe"] for r in rows),
        "adaptive_approval_changes": sum(
            r["adaptive_full_arrival_posthoc"]["approve"] != r["codec"]["adaptive"]["approve"]
            for r in rows
        ),
    }
    report = {
        "provenance": "Đối chiếu độc lập do agent SMR hỗ trợ Doan Van Tai, 07/12/2026",
        "raw_sha256": actual_sha256, "totals": tally(rows),
        "by_family": {family: tally([r for r in rows if r["family"] == family])
                      for family in config["families"]},
        "by_jitter": {jitter: tally([r for r in rows if r["jitter"] == jitter])
                      for jitter in config["clock_uncertainty_slots"]},
        "phase_adaptive_pairs_on_safe": {
            f"phase_{int(phase)}_adaptive_{int(adaptive)}": sum(
                row["safe"] and row["codec"]["phase"]["approve"] == phase
                and row["codec"]["adaptive"]["approve"] == adaptive for row in rows
            )
            for phase, adaptive in product((False, True), repeat=2)
        },
        "adaptive_partition_diagnostics": partition_diagnostics,
        "adaptive_full_arrival_posthoc": full_arrival_sensitivity,
        "decisions_comparison": None,
        "cases": rows,
    }
    export(report)
    print(json.dumps({k: report[k] for k in (
        "raw_sha256", "totals", "adaptive_partition_diagnostics", "adaptive_full_arrival_posthoc"
    )}, indent=2))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--compare", action="store_true",
                        help="Compare decisions.csv with precomputed raw-only audit.")
    if parser.parse_args().compare:
        compare_locked_csv()
    else:
        rescore_locked_raw()


if __name__ == "__main__":
    main()
