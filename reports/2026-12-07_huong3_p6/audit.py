"""Reconstruct LTE UM queue state directly from native SAP taps."""
from collections import Counter, defaultdict
import csv
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "2026-12-07_huong3_long_paper"))
from experiment_v2 import packet_misses

NS = 1_000_000
CONFIG = json.loads((ROOT / "config.json").read_text())
START, END, SERVICE_END = [CONFIG[key] for key in ("ingress_start_ms", "ingress_end_ms", "service_end_ms")]
DEADLINES = CONFIG["deadlines_ms"]
UNIT = CONFIG["target_packet_pdcp_bytes"]


def trace(row):
    path = ROOT / row["csv"]
    raw = path.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == row["sha256"]
    records = [(x["kind"], *map(int, (x["t_ns"], x["seq"], x["site"], x["rnti"], x["bytes"])))
               for x in csv.DictReader(raw.decode().splitlines())]
    assert len(records) == row["rows"]
    assert all(a[1] <= b[1] for a, b in zip(records, records[1:]))
    return records


def evaluate(events):
    tx, ins, left, last_tx, rd, rx, drops = {}, {}, {}, {}, {}, {}, {}
    bsr_checks, buffered_bytes = 0, 0
    granted, pieces, pdu_bytes, overhead, delivered, pre_rx = (Counter() for _ in range(6))
    piece_sizes, piece_times = defaultdict(list), defaultdict(set)
    slot_all, slot_eligible = Counter(), Counter()
    max_buffer = 0
    slot_q_packets, slot_q_bytes = {}, {}
    slot_to_snapshot = START
    competing_initial = None
    byte_tx, seen_rnti = 0, None
    for kind, time, seq, site, rnti, amount in events:
        if kind not in {"tx"}:
            if seen_rnti is None:
                seen_rnti = rnti
            assert seen_rnti == rnti
        while slot_to_snapshot <= SERVICE_END and time >= slot_to_snapshot * NS:
            tick = slot_to_snapshot
            slot_q_packets[tick], slot_q_bytes[tick] = len(left), buffered_bytes
            if tick == START:
                competing_initial = len(set(ins) - set(rd) - set(drops))
            slot_to_snapshot += 1
        slot = time // NS
        if kind == "tx":
            assert seq not in tx
            tx[seq] = (time, site)
        elif kind == "ing":
            assert seq in tx and tx[seq][0] <= time and seq not in ins and amount == UNIT
            ins[seq], left[seq] = time, amount
            buffered_bytes += amount
            slot_all[slot] += 1
            if START <= slot < END:
                slot_eligible[slot] += 1
        elif kind == "piece":
            assert seq in left and amount <= left[seq] and amount > 0
            # Python dict retains insertion order. A partly submitted PDU stays at the queue head.
            assert seq == next(iter(left)), (seq, next(iter(left)))
            left[seq] -= amount
            byte_tx += amount
            buffered_bytes -= amount
            pieces[slot] += amount
            piece_sizes[seq].append(amount)
            piece_times[seq].add(time)
            if left[seq] == 0:
                del left[seq]
                last_tx[seq] = time
        elif kind == "drop":
            assert seq in left and left[seq] == amount == UNIT and seq not in drops
            buffered_bytes -= left.pop(seq)
            drops[seq] = time
        elif kind == "pdu":
            pdu_bytes[slot] += amount
        elif kind == "overhead":
            overhead[slot] += amount
        elif kind == "bsr":
            assert amount == buffered_bytes + 2 * len(left), (time, amount, buffered_bytes, len(left))
            bsr_checks += 1
        elif kind == "mac":
            granted[slot] += amount
        elif kind == "reassemble":
            assert seq in last_tx and last_tx[seq] <= time and seq not in rd
            assert amount == UNIT
            rd[seq] = time
            delivered[slot] += 1
        elif kind == "rx":
            assert seq in rd and rd[seq] == time and seq not in rx and amount == 500
            rx[seq] = time
            pre_rx[slot] += 1
        else:
            raise ValueError(kind)
        max_buffer = max(max_buffer, buffered_bytes)
    while slot_to_snapshot <= SERVICE_END:
        slot_q_packets[slot_to_snapshot], slot_q_bytes[slot_to_snapshot] = len(left), buffered_bytes
        slot_to_snapshot += 1
    assert byte_tx + buffered_bytes + len(drops) * UNIT == len(ins) * UNIT
    assert len(ins) == len(tx)
    assert rd == rx and all(sum(piece_sizes[seq]) == UNIT for seq in rd)
    assert all(pdu_bytes[s] == pieces[s] + overhead[s] for s in pdu_bytes)
    slots = range(START, SERVICE_END)
    arrivals = [slot_eligible[s] for s in range(START, END)]
    cohort = [seq for seq in ins if START * NS <= ins[seq] < END * NS]
    q0 = slot_q_packets[START]
    occupied = [s for s in slots if slot_q_packets[s]]
    mac_proxy = [granted[s] // UNIT for s in slots]
    tx_proxy = [sum(t // NS == s for t in last_tx.values()) for s in slots]
    reassemble_proxy = [delivered[s] for s in slots]
    analyses = []
    for d in DEADLINES:
        late = [seq for seq in cohort if seq not in rd or rd[seq] - ins[seq] > d * NS]
        tx_late = [seq for seq in cohort if seq not in rd or rd[seq] - tx[seq][0] > d * NS]
        rs_count = packet_misses(arrivals, reassemble_proxy, competing_initial, len(arrivals), d)
        tx_count = packet_misses(arrivals, tx_proxy, q0, len(arrivals), d)
        grants_count = packet_misses(arrivals, mac_proxy, q0, len(arrivals), d)
        binned_late = sum(seq not in rd or rd[seq] // NS - ins[seq] // NS >= d for seq in cohort)
        analyses.append(dict(deadline=d, actual=len(late), sender_deadline=len(tx_late),
                             actual_binned=binned_late, mac_proxy=grants_count,
                             tx_proxy=tx_count, reassembly_proxy=rs_count))
    offsets = [rd[seq] - last_tx[seq] for seq in cohort if seq in rd]
    return {
        "sent": len(tx), "pdcp_ingress": len(ins), "cohort_count": len(cohort),
        "prearrival_cohort_sent_from_source": sum(tx[seq][1] == 0 for seq in cohort),
        "prearrival_cohort_sent_from_destination": sum(tx[seq][1] == 1 for seq in cohort),
        "distinct_ingress_delay_ns": sorted({ins[seq] - tx[seq][0] for seq in cohort}),
        "bsr_assertions": bsr_checks, "discarded_sdus": len(drops),
        "scope_discards": sum(seq in drops for seq in cohort),
        "scope_reassembled": sum(seq in rd for seq in cohort),
        "scope_submitted": sum(seq in last_tx for seq in cohort),
        "scope_split_over_slots": sum(len(piece_times[seq]) > 1 for seq in cohort),
        "scope_egress_not_same_ms": sum(rd[seq] // NS != last_tx[seq] // NS for seq in cohort if seq in rd),
        "scope_shift_submit_to_reassemble_ns": offsets,
        "q0_bytes": slot_q_bytes[START], "q0_pending_tx": q0, "q0_pending_reassembly": competing_initial,
        "q0_mac_inflight": competing_initial - q0,
        "max_buffer_bytes": max_buffer, "remaining_bytes_at_stop": buffered_bytes,
        "backlogged_start_slots": len(occupied),
        "grants_no_submit_slots": sum(granted[s] > 0 and pieces[s] == 0 for s in slots),
        "grants_no_completion_from_backlogged_slots": sum(granted[s] > 0 and delivered[s] == 0 for s in occupied),
        "completion_no_grant_slots": sum(delivered[s] > 0 and granted[s] == 0 for s in slots),
        "granted_bytes": [granted[s] for s in slots],
        "pdu_bytes": [pdu_bytes[s] for s in slots],
        "payload_bytes_submitted": [pieces[s] for s in slots],
        "completed_bytes": [UNIT * delivered[s] for s in slots],
        "q_bytes_start": [slot_q_bytes[s] for s in slots],
        "traces": analyses,
    }


def summarize(records, raw_summary):
    def sum_field(name, prefix):
        return sum(r[name] for r in records if r["mode"] == prefix)

    regular = [r for r in records if r["mode"] == "regular"]
    probe = [r for r in records if r["mode"] == "probe"]
    ordinals = ("pdcp_ingress", "cohort_count", "bsr_assertions", "discarded_sdus", "scope_discards",
                "scope_reassembled", "scope_submitted", "scope_split_over_slots", "scope_egress_not_same_ms",
                "q0_bytes", "q0_pending_tx", "q0_pending_reassembly", "q0_mac_inflight", "backlogged_start_slots",
                "grants_no_submit_slots", "grants_no_completion_from_backlogged_slots", "completion_no_grant_slots")
    summary = {prefix: {k: sum_field(k, prefix) for k in ordinals} for prefix in ("regular", "probe")}
    out = {}
    for qi, d in enumerate(DEADLINES):
        labels = [r["traces"][qi]["actual"] * 20 <= r["cohort_count"] for r in regular]
        result = {"compliant": sum(labels), "noncompliant": len(regular) - sum(labels)}
        result["misses_exact_ran"] = sum(r["traces"][qi]["actual"] for r in regular)
        for metric in ("sender_deadline", "actual_binned", "mac_proxy", "tx_proxy", "reassembly_proxy"):
            approved = [r["traces"][qi][metric] * 20 <= r["cohort_count"] for r in regular]
            result[metric] = {
                "total_misses": sum(r["traces"][qi][metric] for r in regular),
                "exact_miss_count_changed_cases": sum(r["traces"][qi][metric] != r["traces"][qi]["actual"] for r in regular),
                "approved_compliant": sum(a and y for a, y in zip(approved, labels, strict=True)),
                "approved_noncompliant": sum(a and not y for a, y in zip(approved, labels, strict=True)),
            }
        out[d] = result
    delays = sorted(itertools_delay for r in regular for itertools_delay in r["scope_shift_submit_to_reassemble_ns"])
    diag = {
        "tap_controls": raw_summary["bypass"],
        "radio_pairs_grant_profile_differs": sum(q["granted_bytes"] != p["granted_bytes"]
                                                  for q, p in zip(regular, probe, strict=True)),
        "radio_pairs_zero_backlog_at_slot_start_regular": sum(r["backlogged_start_slots"] < SERVICE_END - START for r in regular),
        "saturation_probe_all_slots_backlogged": sum(r["backlogged_start_slots"] == SERVICE_END - START for r in probe),
        "native_regular_slots": len(regular) * (SERVICE_END - START),
        "regular_episodes_q0_inflight_positive": sum(r["q0_mac_inflight"] > 0 for r in regular),
        "submit_to_reassemble_ns": [delays[0], delays[len(delays) // 2], delays[-1]],
    }
    return {"modes": summary, "deadline_results_ms": out, "diagnostics": diag, "raw": raw_summary}


def main():
    manifest = json.loads((ROOT / "manifest.json").read_text())
    data = {(row["id"], row["mode"]): trace(row) for row in manifest}
    chosen = {"tx", "rx", "mac"}
    for case_id in CONFIG["bypass_ids"]:
        tapped = [x for x in data[case_id, "regular"] if x[0] in chosen]
        assert tapped == data[case_id, "bypass"], case_id
    raw_summary = dict(Counter(row["mode"] for row in manifest))
    results = [dict(row, **evaluate(data[row["id"], row["mode"]])) for row in manifest
               if row["mode"] != "bypass"]
    with (ROOT / "episodes.jsonl").open("x") as file:
        for row in results:
            file.write(json.dumps(row, separators=(",", ":")) + "\n")
    metrics = summarize(results, raw_summary)
    with (ROOT / "summary.json").open("x") as file:
        json.dump(metrics, file, indent=2)
        file.write("\n")
    print(json.dumps(metrics, indent=2))


if __name__ == "__main__":
    main()
