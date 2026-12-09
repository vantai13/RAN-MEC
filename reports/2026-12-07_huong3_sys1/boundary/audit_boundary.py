"""Cross-check archived P6 boundary semantics from original CSV events."""
import argparse
import csv
import hashlib
import json
import statistics
from collections import Counter, defaultdict
from pathlib import Path

NS = 1_000_000
SWITCH_MS = 336


def read_csv(root, member):
    path = root / member["csv"]
    with path.open("rb") as file:
        assert hashlib.file_digest(file, "sha256").hexdigest() == member["sha256"]
    with path.open() as file:
        rows = [{key: value if key == "kind" else int(value) for key, value in row.items()}
                for row in csv.DictReader(file)]
    assert len(rows) == member["rows"]
    return rows


def collect(events):
    by_seq = {kind: {} for kind in ("tx", "ing", "drop", "reassemble", "rx")}
    pieces = defaultdict(list)
    samples = {kind: Counter() for kind in ("mac", "pdu", "piece", "overhead", "reassemble")}
    for row in events:
        kind, seq = row["kind"], row["seq"]
        if kind in by_seq:
            assert seq not in by_seq[kind], (kind, seq)
            by_seq[kind][seq] = row
        if kind == "piece":
            pieces[seq].append(row)
        if kind in samples:
            samples[kind][row["t_ns"] // NS] += (1 if kind == "reassemble" else row["bytes"])
    return by_seq, pieces, samples


def snapshot(by_seq, pieces, t_ms, unit):
    ing, dropped, reassembled = (by_seq[key] for key in ("ing", "drop", "reassemble"))
    t_ns = t_ms * NS
    ids = (seq for seq, row in ing.items() if row["t_ns"] < t_ns)
    rows = [seq for seq in ids if (seq not in dropped or dropped[seq]["t_ns"] >= t_ns)
            and (seq not in reassembled or reassembled[seq]["t_ns"] >= t_ns)]
    queued, queued_sizes, partial, air = [], [], [], []
    for seq in rows:
        sent = sum(r["bytes"] for r in pieces[seq] if r["t_ns"] < t_ns)
        assert 0 <= sent <= unit, (seq, sent)
        if sent == unit:
            air.append(seq)
        else:
            queued.append(seq)
            queued_sizes.append(unit - sent)
            if sent:
                partial.append(seq)
    return {"pending_tx_packets": len(queued), "pending_tx_bytes": sum(queued_sizes),
            "partially_submitted_packets_with_unsent_bytes": len(partial),
            "fully_submitted_pending_reassembly_packets": len(air),
            "all_pending_packets": len(rows), "fully_submitted_pending_ids": air,
            "pending_tx_ids": queued}


def fifo(arrivals, capacity, pending, deadline):
    """Independent cohort computation. Service to old work cannot count as a new completion."""
    late = 0
    for t, count in enumerate(arrivals):
        by_due = sum(capacity[t:t+deadline])
        late += min(count, max(0, pending + count - by_due))
        pending = max(0, pending + count - capacity[t])
    return late


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--p6", required=True, type=Path)
    cli.add_argument("--output", required=True, type=Path)
    args = cli.parse_args()
    root = args.p6
    manifest = json.loads((root / "manifest.json").read_text())
    config = json.loads((root / "config.json").read_text())
    start, end, stop = (config[key] for key in ("ingress_start_ms", "ingress_end_ms", "service_end_ms"))
    unit = config["target_packet_pdcp_bytes"]
    dls = config["deadlines_ms"]
    totals = {d: Counter() for d in dls}
    cuts = {t: Counter() for t in (start, SWITCH_MS)}
    slots = Counter()
    delays = []
    examples = {}
    mismatches = Counter()
    profiles = {}
    packet_counts = Counter()
    for episode in manifest:
        if episode["mode"] == "bypass":
            continue
        info, pieces, samples = collect(read_csv(root, episode))
        grants = samples["mac"]
        case = episode["id"]
        profiles[case, episode["mode"]] = [grants[t] for t in range(start, stop)]
        if episode["mode"] != "regular":
            continue
        ing, reassembled, udp = (info[key] for key in ("ing", "reassemble", "rx"))
        eligible = {seq: r["t_ns"] for seq, r in ing.items() if start * NS <= r["t_ns"] < end * NS}
        assert all(seq in reassembled for seq in eligible)
        if not eligible:
            raise ValueError(f"No eligible regular packets in case {case}")
        packet_counts["eligible"] += len(eligible)
        for seq in eligible:
            spans = {piece["t_ns"] // NS for piece in pieces[seq]}
            assert sum(piece["bytes"] for piece in pieces[seq]) == unit
            last = max(piece["t_ns"] for piece in pieces[seq])
            arrival = reassembled[seq]["t_ns"]
            assert arrival > last
            packet_counts["spread_over_slots"] += len(spans) > 1
            packet_counts["completed_later_slot"] += arrival // NS > last // NS
            packet_counts["reassembly_equals_udp_at_same_timestamp"] += arrival == udp[seq]["t_ns"]
            delays.append(arrival - last)
            if len(spans) > 1 and "fragmented" not in examples:
                examples["fragmented"] = {"case": case, "seq": seq, "ingress_ns": ing[seq]["t_ns"],
                                          "pieces": [[p["t_ns"], p["bytes"]] for p in pieces[seq]],
                                          "reassembled_ns": arrival, "last_tx_ns": last}
        for t in cuts:
            row = snapshot(info, pieces, t, unit)
            if t == start:
                initial = row
            for key, count in row.items():
                if not isinstance(count, list):
                    cuts[t][key] += count
            cuts[t]["episodes_with_fully_submitted_pending"] += bool(row["fully_submitted_pending_ids"])
            cuts[t]["episodes_with_partial_pending"] += row["partially_submitted_packets_with_unsent_bytes"] > 0
            if not row["pending_tx_ids"] and row["fully_submitted_pending_ids"] and f"empty_tx_{t}" not in examples:
                examples[f"empty_tx_{t}"] = {"case": case, **row}
        for t in range(start, stop):
            queued = snapshot(info, pieces, t, unit)["pending_tx_bytes"] > 0
            complete = samples["reassemble"][t]
            grant = grants[t]
            slots["slots"] += 1
            slots["tx_nonempty"] += queued
            if queued and grant and not complete:
                slots["nonempty_tx_grant_without_completion"] += 1
                examples.setdefault("grant_without_completion", {"case": case, "slot_ms": t, "grant_bytes": grant,
                                                                   "rlc_payload_bytes": samples["piece"][t],
                                                                   "rlc_pdu_bytes": samples["pdu"][t]})
            if complete and not grant:
                slots["completion_without_same_slot_grant"] += 1
                examples.setdefault("completion_without_grant", {"case": case, "slot_ms": t,
                                                                   "reassembled_packets": complete})
        by_arrivals = Counter(t // NS for t in eligible.values())
        arrivals = [by_arrivals[t] for t in range(start, end)]
        same = [grants[t] // unit for t in range(start, stop)]
        delayed = [grants[t-3] // unit for t in range(start, stop)]
        delayed_trimmed = [max(0, grants[t-3] - samples["overhead"][t-3]) // unit for t in range(start, stop)]
        replay = [samples["reassemble"][t] for t in range(start, stop)]
        denom = config["target_miss_denominator"]
        numer = config["target_miss_numerator"] * len(eligible)
        for d in dls:
            actual = sum(reassembled[seq]["t_ns"] - t > d * NS for seq, t in eligible.items())
            real_ok = actual * denom <= numer
            totals[d]["compliant" if real_ok else "noncompliant"] += 1
            totals[d]["radio_ingress_deadline_missed_packets"] += actual
            for method, series, pending in (
                ("same_slot_tbs", same, initial["pending_tx_packets"]),
                ("tbs_plus_3ms", delayed, initial["all_pending_packets"]),
                ("tbs_minus_rlc_overhead_plus_3ms", delayed_trimmed, initial["all_pending_packets"]),
                ("completion_replay", replay, initial["all_pending_packets"]),
            ):
                misses = fifo(arrivals, series, pending, d)
                predicted_ok = misses * denom <= numer
                totals[d][f"{method}_true_approvals"] += predicted_ok and real_ok
                totals[d][f"{method}_off_outcome_approvals"] += predicted_ok and not real_ok
                if method == "completion_replay":
                    totals[d]["same_episode_replay_exact_miss_count_matches"] += misses == actual
                if predicted_ok and not real_ok:
                    examples.setdefault(f"false_approval_{d}_{method}", {"case": case, "deadline_ms": d,
                                                                         "eligible": len(eligible),
                                                                         "actual_misses": actual, "proxy_misses": misses})
    for row in manifest:
        if row["mode"] == "regular":
            i = row["id"]
            mismatches[row["scheduler"]] += profiles[i, "regular"] != profiles[i, "probe"]
    result = {
        "source_csv_fields": ["kind", "t_ns", "seq", "site", "rnti", "bytes"],
        "regular_packets": packet_counts, "snapshot_before_exact_clock_boundary_ms": cuts,
        "regular_slot_checks": slots,
        "last_tx_to_reassembly_ns": [min(delays), statistics.median(delays), max(delays)],
        "grant_profile_changes_in_saturated_probe": mismatches,
        "deadline_results": totals, "examples": examples,
    }
    with args.output.open("x", encoding="utf-8") as file:
        json.dump(result, file, indent=2)
        file.write("\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
