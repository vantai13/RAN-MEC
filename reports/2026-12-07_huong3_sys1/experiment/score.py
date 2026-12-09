"""Score advertised reservation against native queue events and UE completions."""
from collections import Counter, defaultdict
import csv
import hashlib
import io
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parents[1] / "2026-12-07_huong3_long_paper"))
from experiment_v2 import close_intervals, interval_matrix, misses_bound

C = json.loads((ROOT / "config.json").read_text())
NS_MS = 1_000_000
T0, T1, S1 = (C[k] for k in ("release_start_ms", "release_end_exclusive_ms", "opportunity_end_inclusive_ms"))
RATE = C["advertised_packets_per_opportunity"]
LAG = C["advertised_post_tx_lag_ms"]
UNIT = C["eligible_pdcp_bytes"]
DEADLINES = C["designed_deadlines_ms"]


def freeze(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def score(row):
    filename = ROOT / row["path"]
    raw = filename.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == row["sha256"], filename
    records = [(r["kind"], *map(int, (r["t_ns"], r["seq"], r["site"], r["rnti"], r["bytes"])))
               for r in csv.DictReader(io.StringIO(raw.decode()))]
    case = {key: row[key] for key in ("mode", "id", "distance", "rate", "background", "rng_run")}
    if row["return_code"] != 0:
        return dict(case, status="CAPTURE_FAILURE")
    tx, ing, submitted, rd, drops, in_tx = ({ } for _ in range(6))
    planned, grants, site_count = Counter(), Counter(), Counter()
    pushed = defaultdict(list)
    transmitted = Counter()
    bsr, buffered_bytes = 0, 0
    assert all(a[1] <= b[1] for a, b in zip(records, records[1:]))
    assert row["rows"] == len(records)
    for kind, t, k, site, rnti, value in records:
        if kind == "plan":
            assert t == 0 and k not in planned and rnti == 0
            planned[k] = value
        elif kind == "tx":
            assert k not in tx
            tx[k] = (t, site)
        elif kind == "ing":
            assert value == UNIT and k in tx and k not in ing and tx[k][0] <= t
            ing[k], in_tx[k] = t, value
            buffered_bytes += value
        elif kind == "piece":
            assert k == next(iter(in_tx)) and 0 < value <= in_tx[k]
            assert t % NS_MS == 0
            in_tx[k] -= value
            buffered_bytes -= value
            pushed[k].append(t)
            if not in_tx[k]:
                submitted[k] = t
                transmitted[t] += 1
                del in_tx[k]
        elif kind == "drop":
            assert k not in drops and in_tx[k] == value == UNIT
            drops[k] = t
            buffered_bytes -= in_tx.pop(k)
        elif kind == "bsr":
            assert buffered_bytes + 2 * len(in_tx) == value
            bsr += 1
        elif kind == "reassemble":
            assert k in submitted and submitted[k] <= t and k not in rd
            rd[k] = t
        elif kind == "rx":
            assert rd[k] == t
        elif kind == "mac":
            assert t % NS_MS == 0
            grants[t] += value
        else:
            assert kind in {"pdu", "overhead"}, kind
    assert set(ing) == set(tx)
    eligibility = [k for k, t in ing.items() if T0 * NS_MS <= t < T1 * NS_MS]
    check_plan = Counter(ing[k] // NS_MS for k in eligibility)
    valid_arrivals = all(planned[s] == check_plan[s] for s in range(T0, T1))
    for k in eligibility:
        site_count[tx[k][1]] += 1
    start = T0 * NS_MS
    assert start not in ing.values()
    q0 = sum(t < start and submitted.get(k, float("inf")) > start and k not in drops for k,t in ing.items())
    # A packet whose last fragment entered MAC exactly at 320 ms is in flight, not in TX backlog.
    in_flight = [k for k, t in submitted.items() if t <= start < rd.get(k, float("inf"))]
    work = []
    floor_violations, grant_guard_violations, empty_ticks = 0, 0, 0
    for s in range(T0 + 1, S1 + 1):
        t = s * NS_MS
        q = sum(a < t and submitted.get(k, float("inf")) >= t and drops.get(k, float("inf")) >= t
                for k, a in ing.items())
        minimum = min(q, RATE)
        delivered = transmitted[t]
        assert delivered <= q
        if minimum:
            floor_violations += delivered < minimum
        else:
            empty_ticks += 1
        if q >= RATE:
            grant_guard_violations += grants[t] < C["required_grant_guard_bytes"]
        work.append({"ms": s, "start_packets": q, "new_submitted": delivered, "required": minimum, "grant": grants[t]})
    eligible_staged = set(in_flight) | {k for k, t in submitted.items() if start < t <= S1 * NS_MS}
    pipeline_violators = sorted(k for k in eligible_staged
                               if rd.get(k, float("inf")) - submitted[k] > LAG * NS_MS)
    lag = [rd[k] - submitted[k] for k in eligible_staged if k in rd]
    started_drops = [(k, t) for k, t in drops.items() if start <= t <= S1 * NS_MS]
    valid_trace = valid_arrivals and not floor_violations and not pipeline_violators and not started_drops
    n = T1 - T0
    a = [planned[s] for s in range(T0, T1)]
    p = [0]
    for count in a:
        p.append(p[-1] + count)
    arrival_envelope = close_intervals(interval_matrix(n, lambda u, v: p[v] - p[u]))
    opportunities = [RATE] * (S1 - T0)
    decisions = {}
    for d in DEADLINES:
        due = d * NS_MS
        submit_d = d - LAG
        assert submit_d >= 1
        observed_miss = sum(rd.get(k, float("inf")) - ing[k] > due for k in eligibility)
        bound = misses_bound(arrival_envelope, opportunities, q0, submit_d)[0]
        late_at_cutoff = sum(submitted.get(k, float("inf")) > (ing[k] // NS_MS + submit_d) * NS_MS
                             for k in eligibility)
        compliant = observed_miss * 20 <= len(eligibility)
        pass_bound = p[-1] > 0 and bound * 20 <= p[-1]
        if valid_trace:
            assert observed_miss <= late_at_cutoff <= bound, (case, d, observed_miss, late_at_cutoff, bound)
        decisions[str(d)] = dict(misses=observed_miss, compliant=compliant, bound=bound, pass_bound=pass_bound,
                                 submit_horizon=submit_d, late_at_submission_cutoff=late_at_cutoff)
    return dict(case, status="SCORED", eligible=len(eligibility), planned_packets=p[-1], valid_arrivals=valid_arrivals,
                bsr_checks=bsr, source_counts=dict(site_count), q0_tx=q0, q0_in_flight=len(in_flight),
                violations=dict(slot_floor=floor_violations, lag=len(pipeline_violators),
                                drops=len(started_drops), grant_guard=grant_guard_violations),
                pipeline_violator_sequences=pipeline_violators, max_success_lag_ns=max(lag, default=None),
                stage_packets=len(eligible_staged), native_unreassembled=sum(k not in rd for k in eligibility),
                native_missing_sent=sum(k not in submitted for k in eligibility),
                slot_count=len(work), empty_slots=empty_ticks, slots_with_no_grant=sum(not x["grant"] for x in work),
                bsr_and_stage_valid_on_trace=valid_trace, decisions=decisions, opportunities=work)


def aggregate(group):
    available = [r for r in group if r["status"] == "SCORED"]
    summary = {"attempted": len(group), "scored": len(available),
               "eligible": sum(r["eligible"] for r in available),
               "n_valid_on_trace": sum(r["bsr_and_stage_valid_on_trace"] for r in available),
               "n_arrival_profiles_match": sum(r["valid_arrivals"] for r in available),
               "slot_count": sum(r["slot_count"] for r in available),
               "slot_count_empty": sum(r["empty_slots"] for r in available),
               "slot_count_no_grant": sum(r["slots_with_no_grant"] for r in available),
               "stage_packets": sum(r["stage_packets"] for r in available),
               "total_q0_tx_packets": sum(r["q0_tx"] for r in available),
               "total_q0_in_flight": sum(r["q0_in_flight"] for r in available),
               "native_unreassembled": sum(r["native_unreassembled"] for r in available),
               "native_missing_sent": sum(r["native_missing_sent"] for r in available),
               "bsr_checks": sum(r["bsr_checks"] for r in available)}
    summary["violation_episodes"] = {metric: sum(r["violations"][metric] > 0 for r in available)
                                     for metric in ("slot_floor", "lag", "drops", "grant_guard")}
    summary["violation_counts"] = {metric: sum(r["violations"][metric] for r in available)
                                  for metric in ("slot_floor", "lag", "drops", "grant_guard")}
    summary["main"] = {}
    for d in map(str, DEADLINES):
        stats = Counter()
        for r in available:
            dec = r["decisions"][d]
            stats["compliant"] += dec["compliant"]
            stats["noncompliant"] += not dec["compliant"]
            stats["packet_misses"] += dec["misses"]
            stats["advertised_cert_true"] += dec["pass_bound"] and dec["compliant"]
            stats["advertised_cert_false"] += dec["pass_bound"] and not dec["compliant"]
            stats["advertised_approved_with_violation"] += dec["pass_bound"] and not r["bsr_and_stage_valid_on_trace"]
        summary["main"][d] = dict(stats)
    return summary


if __name__ == "__main__":
    records = [score(row) for row in json.loads((ROOT / "manifest.json").read_text())]
    with (ROOT / "scored.jsonl").open("x") as output:
        for r in records:
            output.write(json.dumps(r, separators=(",", ":")) + "\n")
    by_mode = {mode: aggregate([r for r in records if r["mode"] == mode]) for mode in C["modes"]}
    with (ROOT / "summary.json").open("x") as output:
        json.dump(by_mode, output, indent=2)
        output.write("\n")
    print(json.dumps(by_mode, indent=2))
