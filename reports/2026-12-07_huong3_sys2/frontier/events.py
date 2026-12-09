"""SYS2 exact observation extraction at the locked RLC / UE boundaries."""
from collections import Counter, defaultdict
import csv
import hashlib
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CFG = json.loads((ROOT / "config.json").read_text())
NS = 1_000_000
T0 = CFG["start_ms"] * NS
T1 = CFG["ingress_end_ms"] * NS
H = CFG["service_end_ms"] * NS
UNIT = CFG["packet_size_bytes"]
OPPORTUNITIES = tuple(range(T0 + NS, H + NS, NS))
PLAN_KEYS = {t + int(t >= CFG["application_switch_ms"]) for t in range(T0 // NS, T1 // NS)}


def digest(path):
    with Path(path).open("rb") as file:
        return hashlib.file_digest(file, "sha256").hexdigest()


def packet_events(rows):
    plan, ingress, submit, reassemble, drops, tx = ({} for _ in range(6))
    mac, bytes_left, resource = Counter(), {}, Counter()
    issues, last_time = set(), -1
    for row in rows:
        kind = row["kind"]
        time, seq, nbytes = (int(row[k]) for k in ("t_ns","seq","bytes"))
        if time < last_time:
            issues.add("out_of_time_order")
        last_time = time
        target = {"plan": plan, "tx": tx, "ing": ingress, "reassemble": reassemble, "drop": drops}.get(kind)
        if target is not None:
            if seq in target:
                issues.add(f"duplicate_{kind}")
            target[seq] = nbytes if kind == "plan" else time
        if kind == "plan" and (time != 0 or nbytes <= 0):
            issues.add("invalid_plan_event")
        if kind == "ing":
            if seq not in tx or tx[seq] > time or nbytes != UNIT:
                issues.add("invalid_ingress_event")
            bytes_left[seq] = UNIT
        elif kind == "piece":
            if seq not in bytes_left or not 0 < nbytes <= bytes_left[seq]:
                issues.add("invalid_piece_size_or_id")
                continue
            if seq != next(iter(bytes_left)):
                issues.add("non_fifo_rlc_submission")
            if T0 <= time <= H and (time % NS):
                issues.add("off_grid_rlc_submission")
            bytes_left[seq] -= nbytes
            if bytes_left[seq] == 0:
                submit[seq] = time
                del bytes_left[seq]
        elif kind == "drop":
            if seq not in bytes_left or bytes_left[seq] != UNIT or nbytes != UNIT:
                issues.add("invalid_drop_event")
            bytes_left.pop(seq, None)
        elif kind == "reassemble":
            if seq not in submit or submit[seq] > time or nbytes != UNIT:
                issues.add("reassembly_before_full_submission")
        elif kind == "mac":
            mac[time] += nbytes
        elif kind in {"prb_new", "prb_retx"} and T0 < time <= H:
            role = int(row.get("site", 2))
            resource[f"{role}_{kind}"] += nbytes
    return plan, ingress, submit, reassemble, drops, mac, issues, resource


def inspect(plan, ingress, submit, reassemble, drops, mac, issues, resource, capture_ns):
    planned = [plan.get(t // NS, 0) for t in range(T0, T1, NS)]
    cohort = {seq: t for seq, t in ingress.items() if T0 <= t < T1}
    real_by_slot = Counter(t // NS for t in cohort.values())
    arrival_verified = (set(plan) == PLAN_KEYS and
                        [real_by_slot[t // NS] for t in range(T0, T1, NS)] == planned)
    start_tie = T0 in follower_times(ingress, reassemble, drops)
    if start_tie:
        issues.add("ambiguous_start_boundary_event")
    initial_tx = [seq for seq, t in ingress.items() if t < T0 and submit.get(seq, math.inf) > T0
                  and drops.get(seq, math.inf) > T0]
    initial_if = [seq for seq, t in submit.items() if t <= T0 < reassemble.get(seq, math.inf)]
    if set(initial_tx) & set(initial_if):
        issues.add("initial_stage_overlap")
    if capture_ns < H:
        issues.add("service_horizon_censored")
    by_release = Counter(ingress.values())
    by_submit = Counter(submit.values())
    by_drop = Counter(drops.values())
    ready = [0] * len(OPPORTUNITIES)
    sent = [0] * len(OPPORTUNITIES)
    arrivals_binned = Counter()
    drops_binned = Counter()
    for time, count in by_release.items():
        if T0 < time < H:
            arrivals_binned[(time // NS + 1) * NS] += count
    for time, count in by_drop.items():
        if T0 < time <= H:
            # Drop at the exact opportunity acts after the pre-opportunity snapshot.
            drops_binned[(time // NS + 1) * NS] += count
    q = len(initial_tx)
    for i, time in enumerate(OPPORTUNITIES):
        q += arrivals_binned[time] - drops_binned[time]
        ready[i] = q
        sent[i] = by_submit[time]
        q -= sent[i]
        if q < 0:
            issues.add("submission_beyond_ready_work")
    if any(time in by_release for time in OPPORTUNITIES if time < T1):
        issues.add("arrival_ambiguous_at_opportunity")
    if any(T0 <= time <= H for time in drops.values()):
        issues.add("protected_drop")
    staged = set(initial_if) | {seq for seq, t in submit.items() if T0 < t <= H}
    return {"plan": planned, "arrival_verified": arrival_verified, "issues": sorted(issues),
            "q_tx": len(initial_tx), "q_if": len(initial_if), "q_if_sequences": sorted(initial_if),
            "stage1_ready": ready, "stage1_submitted": sent,
            "stage1_tbs": [mac[time] for time in OPPORTUNITIES],
            "tail_pairs": [[submit[seq], reassemble.get(seq)] for seq in sorted(staged)],
            "outcome_pairs": [[t, submit.get(seq), reassemble.get(seq)] for seq, t in sorted(cohort.items())],
            "capture_ns": capture_ns, "resource_prb_ttis": dict(resource)}


def follower_times(*parts):
    return {t for part in parts for t in part.values()}


def source_records(manifest):
    if isinstance(manifest, list):
        return manifest
    for key in ("records","cases","episodes"):
        if key in manifest:
            return manifest[key]
    raise ValueError("Missing list of episode records in native manifest")


def read_native(directory, manifest_path, capture_default):
    manifest = json.loads(manifest_path.read_text())
    for record in source_records(manifest):
        rel = record.get("path") or record.get("csv")
        if rel is None:
            raise ValueError(f"Missing trace path: {record}")
        assert record["rlc_sdu_bytes"] == UNIT
        assert record["native_opportunities"] == [t // NS for t in OPPORTUNITIES]
        assert record["plan_eligible"] == [T0 // NS, T1 // NS]
        path = directory / rel
        assert digest(path) == record["sha256"], rel
        with path.open(newline="", encoding="utf-8") as stream:
            raw_rows = list(csv.DictReader(stream))
        assert len(raw_rows) == record["rows"], rel
        capture_ns = record.get("capture_stop_ns") or int(record.get("stop_ms", capture_default) * NS)
        assert capture_ns <= capture_default * NS
        # Unknown completeness is an explicit observation failure rather than an infinite service claim.
        if record["return_code"]:
            capture_ns = 0
        fields = inspect(*packet_events(raw_rows), capture_ns)
        yield {**record, **fields}
