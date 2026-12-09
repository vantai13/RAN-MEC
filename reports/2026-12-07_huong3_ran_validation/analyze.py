"""Fit from discovery, calibrate once, then evaluate frozen LTE replay rules."""

import csv
import gzip
import json
import math
import statistics
import sys
from bisect import bisect_right
from collections import defaultdict, deque

from capture import LEVELS, ROOT, sha


START = 320
SLOTS = 60
ACTIVE = 48
DEADLINE = 20
SENSITIVITY = (8, 12, 20, 25)
ALPHA = (1, 10)
BLOCKS = (1, 4, 8, 12)
BASE = ("goodput", "grant", "shadow_flat", "knn_simple", "knn_telemetry")
PHASE = ("shadow_phase4", "shadow_phase12", "shadow_adjusted")


def write_json(path, obj):
    with (ROOT / path).open("x", encoding="utf-8") as fp:
        json.dump(obj, fp, indent=2, sort_keys=True)
        fp.write("\n")


def read_json(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def load_raw(split):
    path = ROOT / f"{split}.jsonl.gz"
    if sha(path) != (ROOT / f"{split}.sha256").read_text().split()[0]:
        raise ValueError(f"Invalid raw checksum: {split}")
    with gzip.open(path, "rt", encoding="utf-8") as file:
        yield from (json.loads(line) for line in file)


def mean(values):
    return statistics.fmean(values)


def ns_to_slot(t):
    return (t + 1) // 1_000_000


def parse(entry):
    case = entry["case"]
    tx, rx = {}, {}
    pre = [0] * 64
    pre_grant = [0] * 64
    service = [0] * SLOTS
    grant = [0] * SLOTS
    for kind, ns, seq, site, _rnti, size in entry["events"]:
        slot = ns_to_slot(ns)
        if kind == "tx":
            assert seq not in tx and size == 500
            tx[seq] = (ns, site)
        elif kind == "rx":
            assert seq not in rx and size == 500
            rx[seq] = ns
            if START - len(pre) <= slot < START:
                pre[slot - START + len(pre)] += 1
            if START <= slot < START + SLOTS:
                service[slot - START] += 1
        elif kind == "mac":
            if START - len(pre_grant) <= slot < START:
                pre_grant[slot - START + len(pre_grant)] += size
            if START <= slot < START + SLOTS:
                grant[slot - START] += size
    assert set(rx).issubset(tx) and all(ns >= tx[seq][0] for seq, ns in rx.items())
    active = {seq: ns for seq, (ns, _) in tx.items() if START <= ns_to_slot(ns) < START + ACTIVE}
    site_counts = [sum(tx[seq][1] == site for seq in active) for site in (0, 1)]
    assert all(n > 0 for n in site_counts)
    prior = [(ns, rx[seq]) for seq, (ns, _) in tx.items() if ns_to_slot(ns) < START and seq in rx and ns_to_slot(rx[seq]) < START]
    assert prior
    outstanding = sum(ns_to_slot(ns) < START and (seq not in rx or ns_to_slot(rx[seq]) >= START)
                      for seq, (ns, _) in tx.items())
    misses = {
        d: sum(seq not in rx or rx[seq] - ns > d * 1_000_000 for seq, ns in active.items())
        for d in SENSITIVITY
    }
    late = misses[DEADLINE]
    missing = sum(seq not in rx for seq in active)
    expected = 30 * ACTIVE if case["probe"] else ACTIVE * case["rate"] + 3 * 8
    assert len(active) == expected
    return {
        "case": case, "late": late, "missing": missing, "offered": len(active), "misses": misses,
        "safe": late * 20 <= len(active), "site_counts": site_counts,
        "prior_delay": statistics.median((end - begin) / 1e6 for begin, end in prior),
        "prior_goodput": mean(pre), "prior_grant_equiv": sum(pre_grant) / (len(pre_grant) * 500),
        "prior_outstanding": outstanding, "service": service, "grant": grant,
    }


def materialize(split):
    return [parse(row) for row in load_raw(split)]


def group(row):
    c = row["case"]
    return f"{c['scheduler']}/{c['background']}/{c['distance']}"


def probes_by_group(rows):
    profiles = defaultdict(list)
    for row in rows:
        profiles[group(row)].append(row["service"])
    return dict(profiles)


def matched_profiles(row, profiles):
    if group(row) in profiles:
        return profiles[group(row)]
    return [
        p for key, items in profiles.items() if key.startswith(group(row).rsplit("/", 1)[0] + "/")
        for p in items
    ]


def predict_service(row, profiles, width):
    matches = matched_profiles(row, profiles)
    forecast = []
    for u in range(0, SLOTS, width):
        v = min(u + width, SLOTS)
        rate = mean(sum(profile[u:v]) / (v - u) for profile in matches)
        forecast.extend([rate] * (v - u))
    return forecast


def sim_risk(row, capacity):
    """A forecast score, not a mathematical service guarantee for LTE."""
    rate = row["case"]["rate"]
    lag = min(6, max(1, int(row["prior_delay"]))) - 1
    cohort = deque([-100] * row["prior_outstanding"])
    horizon = len(capacity)
    elapsed = []
    predicted = [rate + 3 * (15 <= t < 23) for t in range(ACTIVE)]
    acc = 0.0
    used = 0
    for tick in range(horizon):
        slot = tick - lag
        if 0 <= slot < ACTIVE:
            cohort.extend([slot] * predicted[slot])
        acc += capacity[tick]
        next_used = math.floor(acc + 1e-9)
        for _ in range(min(next_used - used, len(cohort))):
            start = cohort.popleft()
            if start >= 0:
                elapsed.append(tick - start + 1)
        used = next_used
    elapsed.extend([horizon] * sum(t >= 0 for t in cohort))
    assert len(elapsed) == sum(predicted)
    late = sum(d > DEADLINE for d in elapsed)
    return late / len(elapsed) + 0.01 * mean(elapsed) / horizon


def knn(row, examples, telemetry):
    case = row["case"]

    def distance(other):
        c = other["case"]
        physical = ((case["rate"] - c["rate"]) ** 2
                    + (math.log(case["distance"] / c["distance"]) * 1.3) ** 2
                    + 1.5 * (case["background"] != c["background"])
                    + 1.0 * (case["scheduler"] != c["scheduler"]))
        if telemetry:
            physical += ((row["prior_delay"] - other["prior_delay"]) / 5) ** 2
            physical += 0.2 * (row["prior_grant_equiv"] - other["prior_grant_equiv"]) ** 2
            physical += 0.025 * (row["prior_outstanding"] - other["prior_outstanding"]) ** 2
        return physical

    neighbours = sorted((distance(e), e["case"]["id"], e) for e in examples if e is not row)[:9]
    weights = [1 / (0.2 + gap) for gap, _, _ in neighbours]
    return sum(w * o["late"] / o["offered"] for w, (_, _, o) in zip(weights, neighbours)) / sum(weights)


def scores(row, examples, probe_bank):
    flat = predict_service(row, probe_bank, SLOTS)
    p4, p12 = (predict_service(row, probe_bank, b) for b in (4, 12))
    # The smallest-block forecast keeps the planned contention timeline. This
    # variant blends it with the per-episode grant diagnostic, at a fixed weight.
    grant_equiv = row["prior_grant_equiv"]
    scale = min(1.35, max(0.65, 0.7 + 0.3 * grant_equiv / max(0.1, mean(flat))))
    adjusted = [v * scale for v in p4]
    return {
        "goodput": sim_risk(row, [row["prior_goodput"]] * SLOTS),
        "grant": sim_risk(row, [grant_equiv] * SLOTS),
        "shadow_flat": sim_risk(row, flat),
        "knn_simple": knn(row, examples, False),
        "knn_telemetry": knn(row, examples, True),
        "shadow_phase4": sim_risk(row, p4),
        "shadow_phase12": sim_risk(row, p12),
        "shadow_adjusted": sim_risk(row, adjusted),
    }


def rank_safe(rows):
    positives = [v for safe, v in rows if safe]
    negatives = sorted(v for safe, v in rows if not safe)
    return sum(1 - bisect_right(negatives, s) / len(negatives) for s in positives) / len(positives)


def alpha_gate(bad_scores, score):
    """Inclusive unsafe rank handles ties conservatively."""
    rank = 1 + bisect_right(bad_scores, score)
    return rank * ALPHA[1] <= (len(bad_scores) + 1) * ALPHA[0]


def roc_dev(rows):
    bad = sorted(v for safe, v in rows if not safe)
    return sum(safe and alpha_gate(bad, v) for safe, v in rows)


def choose():
    examples = materialize("dev")
    bank = probes_by_group(materialize("dev_probe"))
    predictions = [(r["safe"], scores(r, examples, bank)) for r in examples]
    stats = {}
    for method in (*BASE, *PHASE):
        values = [(safe, d[method]) for safe, d in predictions]
        stats[method] = {"rank_score_strict": rank_safe(values), "dev_safe_approved": roc_dev(values)}
    select = lambda methods: max(methods, key=lambda m: (stats[m]["dev_safe_approved"], stats[m]["rank_score_strict"]))
    choice = {
        "baseline": select(BASE), "phase": select(PHASE), "dev_safe": sum(safe for safe, _ in predictions),
        "dev_unsafe": sum(not safe for safe, _ in predictions), "statistics": stats,
    }
    write_json("discovery.json", choice)
    print(json.dumps(choice, indent=2))


def reserves(row, bank, width):
    """Estimate complete-block service on the absolute, predeclared timeline."""
    profile = predict_service(row, bank, width)
    return [sum(profile[i:i + width]) for i in range(0, SLOTS, width)]


def block_observed(row, width):
    return [sum(row["service"][i:i + width]) for i in range(0, SLOTS, width)]


def q_upper(values):
    k = math.ceil((len(values) + 1) * (1 - ALPHA[0] / ALPHA[1]))
    if k > len(values):
        raise ValueError("Too few probe calibration cases")
    return sorted(values)[k - 1]


def calibrate():
    for path, checksum in read_json("design.lock.json").items():
        assert sha(ROOT / path) == checksum
    examples = materialize("dev")
    bank = probes_by_group(materialize("dev_probe"))
    cases = materialize("cal")
    probe_rows = materialize("cal_probe")
    unsafe_scores = defaultdict(list)
    for r in cases:
        if not r["safe"]:
            for method, score in scores(r, examples, bank).items():
                unsafe_scores[method].append(score)
    for values in unsafe_scores.values():
        values.sort()
        assert len(values) >= 9
    margins = {}
    for w in BLOCKS:
        residual = [
            max(x - y for x, y in zip(reserves(row, bank, w), block_observed(row, w)))
            for row in probe_rows
        ]
        margins[str(w)] = max(0, q_upper(residual))
    write_json("calibration.json", {"unsafe_scores": dict(unsafe_scores), "margins": margins})
    keys = ("calibration.json", "cal.sha256", "cal_probe.sha256", "discovery.json", "design.lock.json")
    write_json("calibration_receipt.json", {path: sha(ROOT / path) for path in keys})
    print(f"Unsafe calibration episodes per method: {len(next(iter(unsafe_scores.values())))}")
    print(f"Block service margins: {margins}")


def analyze(part):
    for lock_name in ("design.lock.json", "calibration_receipt.json"):
        for path, checksum in read_json(lock_name).items():
            assert sha(ROOT / path) == checksum
    cfg = read_json("discovery.json")
    cal = read_json("calibration.json")
    examples = materialize("dev")
    bank = probes_by_group(materialize("dev_probe"))
    data = materialize(part)
    probe_rows = materialize(f"{part}_probe")
    flags = []
    for r in data:
        scores_row = scores(r, examples, bank)
        in_support = r["case"]["channel"] == "epa" and r["case"]["distance"] in LEVELS[2]
        approval = {m: alpha_gate(cal["unsafe_scores"][m], v) for m, v in scores_row.items()}
        flags.append({
            **r["case"], "safe": int(r["safe"]), "offered": r["offered"], "late": r["late"],
            "missing": r["missing"], "site0": r["site_counts"][0], "site1": r["site_counts"][1],
            "in_support": int(in_support),
            **{f"{m}_score": s for m, s in scores_row.items()},
            **{f"{m}_approve": int(flag) for m, flag in approval.items()},
        })
    with (ROOT / f"{part}_decisions.csv").open("x", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(flags[0]))
        writer.writeheader()
        writer.writerows(flags)
    stats = {}
    for method in (*BASE, *PHASE):
        safe = sum(f["safe"] for f in flags)
        correct = sum(f["safe"] * f[f"{method}_approve"] for f in flags)
        false = sum((1 - f["safe"]) * f[f"{method}_approve"] for f in flags)
        stats[method] = {
            "safe": safe, "unsafe": len(flags) - safe, "true_approve": correct, "false_approve": false,
            "coverage_safe": correct / safe if safe else None,
            "false_approval_rate": false / (len(flags) - safe) if len(flags) > safe else None,
            "supported_approvals": sum(f[f"{method}_approve"] * f["in_support"] for f in flags),
        }
    safe_sensitivity = {
        str(d): sum(r["misses"][d] * 20 <= r["offered"] for r in data) for d in SENSITIVITY
    }
    service = {}
    for w in BLOCKS:
        observed, lower, violations, zeros, raw_misses = 0, 0, 0, 0, 0
        minimum_profile_total = 0
        exceed_grant = 0
        for row in probe_rows:
            realized = block_observed(row, w)
            forecast = reserves(row, bank, w)
            selected = [max(0, math.floor(a - cal["margins"][str(w)] + 1e-9)) for a in forecast]
            matches = matched_profiles(row, bank)
            minimum_profile = [min(p[i] for p in matches) for i in range(SLOTS)]
            minimum_profile_total += sum(minimum_profile)
            observed += sum(realized)
            lower += sum(selected)
            violations += any(l > y for l, y in zip(selected, realized))
            raw_misses += any(l > y for l, y in zip(forecast, realized))
            zeros += sum(selected) == 0
            exceed_grant += sum(row["grant"]) > sum(realized) * 500
        service[str(w)] = {
            "episodes": len(probe_rows), "empirical_floor_violations": violations,
            "uncalibrated_mean_exceeds": raw_misses, "zero_floor_episodes": zeros,
            "reserved_packets": lower, "saturated_received": observed,
            "pointwise_minimum_probe_packet_sum": minimum_profile_total,
            "grant_bytes_exceed_payload_episodes": exceed_grant,
            "reserved_share_of_probe": lower / observed if observed else None,
        }
    selection = {k: cfg[k] for k in ("baseline", "phase")}
    p, b = (stats[selection[k]] for k in ("phase", "baseline"))
    gain = 100 * (p["coverage_safe"] - b["coverage_safe"])
    matches = bool(p["false_approval_rate"] <= 0.1 and p["false_approval_rate"] <= b["false_approval_rate"] and gain >= 5)
    summary = {
        "split": part, "verdict": "SIGNAL" if matches and part == "test" else "BELOW_SCREEN" if part == "test" else "TRANSFER_STRESS",
        "selection": selection, "gain_pp": gain, "decision": stats, "service": service,
        "compliance_counts_by_deadline_ms": safe_sensitivity,
        "offered": sum(x["offered"] for x in flags), "late": sum(x["late"] for x in flags),
        "missing": sum(x["missing"] for x in flags),
    }
    write_json(f"{part}_summary.json", summary)
    print(json.dumps(summary, indent=2))


def checks():
    assert alpha_gate([1] * 9, 0)
    assert not alpha_gate([1] * 9, 1)
    assert not alpha_gate([1] * 8, 0)
    assert q_upper(range(10)) == 9
    assert ns_to_slot(319999999) == 320
    assert sum(parse(next(load_raw("dev")))["site_counts"]) >= ACTIVE
    print("PASS: inclusive calibration rank, finite-sample index, ns-3 tick alignment and frame counts")


if __name__ == "__main__":
    commands = {"choose": choose, "check": checks, "calibrate": calibrate, "test": lambda: analyze("test"),
                "stress": lambda: analyze("stress")}
    commands[sys.argv[1]]()
