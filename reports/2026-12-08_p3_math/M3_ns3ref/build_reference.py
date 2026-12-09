"""Recompute the M3 reference from saved ns-3 CSVs. No simulator is invoked.

Doan Van Tai, 2026-12-08, briefs/M3_ns3ref.md. Analysis code assisted by Codex.
"""
import argparse
from collections import Counter, defaultdict
import csv
import gzip
import hashlib
import io
import json
from pathlib import Path
import sys

OUT = Path(__file__).resolve().parent
REPORTS = OUT.parent.parent
SOURCE = REPORTS / "2026-12-08_huong3_ack_cutover"
AUDIT = REPORTS / "2026-12-08_ranmec_lever" / "AUDIT_paper3"
sys.dont_write_bytecode = True
sys.path.insert(0, str(AUDIT))
from competitor_and_gate import DATA_KINDS  # noqa: E402
from rescore_receiver import summarize  # noqa: E402

MS = 1_000_000
SWITCH_NS = 336 * MS + 100
DEADLINE_NS = 12 * MS
TTI_START, TTI_END = 220, 460
AUDIT_START, AUDIT_END = 320, 368
PANELS = {
    "dev_epa": "dev", "dev_eva": "dev",
    "boost_epa": "dev", "boost_eva": "dev",
    "truth_epa": "truth", "truth_eva": "truth",
    "mac_epa": "dev", "mac_eva": "dev", "mac_confirm": "truth_mac",
}
FIXED = [f"fixed{t}" for t in (332, 336, 340, 344, 348)]
COORDINATE = ("distance", "background", "prefill", "rate")
TTI_FIELDS = (
    "episode_id", "arm", "tti_ms", "ue", "new_prb", "retx_prb", "new_tbs_B",
    "retx_tbs_B", "new_mcs", "retx_mcs", "new_rlc_sdu_bytes_submitted_B",
    "new_rlc_pdu_bytes_submitted_B", "unused_new_grant_B",
    "received_rlc_sdu_bytes_B", "loan_enabled", "inferred_borrowed_full_rbg",
)
QUEUE_FIELDS = (
    "panel", "episode_id", "run", "distance_m", "competitor_profile", "prefill",
    "rate_packets_per_ms", "arm", "tti_ms", "event_t_ns", "sample",
    "queued_rlc_sdu_bytes", "queued_packets", "new_ingress_bytes",
    "new_mac_submission_bytes", "dropped_queued_bytes",
)


def check(condition, where):
    if not condition:
        raise ValueError(str(where))


def dump_json(path, value):
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")
    temporary.replace(path)


def read_manifest(folder):
    path = folder / "manifest.json"
    data = path.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    check(digest == (folder / "manifest.sha256").read_text().split()[0], path)
    rows = json.loads(data)
    saved = {}
    for line in (folder / "scored.jsonl").read_text().splitlines():
        row = json.loads(line)
        key = row["id"], row["arm"]
        check(key not in saved, (folder, key, "duplicate saved score"))
        saved[key] = row
    check(len(rows) == len(saved), (folder, "scored coverage"))
    return rows, digest, saved


def trace_rows(raw):
    lines = iter(raw.splitlines())
    check(next(lines) == b"kind,t_ns,seq,site,rnti,bytes", "unknown trace schema")
    for line in lines:
        kind, t, seq, site, rnti, amount = line.split(b",")
        yield line, kind.decode(), int(t), int(seq), int(site), int(rnti), int(amount)


def scan_trace(folder, row, trajectory):
    raw = (folder / row["path"]).read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    where = folder.name, row["id"], row["arm"]
    check(digest == row["sha256"], (where, "raw SHA256"))
    data_hash = hashlib.sha256()
    events = {kind: {} for kind in ("tx", "rx", "bg_tx", "bg_rx", "plan")}
    events.update(loans=[], request_bytes=0, reply=0, prb={}, tbs=[], prbp=[])
    grants, enabled_at, submissions, received = {}, {}, defaultdict(Counter), Counter()
    queued, queue_total = {}, 0
    queue_buckets = defaultdict(Counter)
    cell_prbs = Counter()
    drops = set()
    first_ingress = {}
    details = {}
    for line, kind, t, seq, site, rnti, amount in trace_rows(raw):
        slot = t // MS
        if kind in DATA_KINDS:
            data_hash.update(line + b"\n")
        if kind in ("tx", "decline"):
            check(seq not in events["tx"], (where, seq, "duplicate offer"))
            events["tx"][seq] = t, kind == "decline"
        elif kind in ("reassemble", "bg_tx", "bg_rx"):
            target = "rx" if kind == "reassemble" else kind
            check(seq not in events[target], (where, seq, "duplicate receive or bg offer"))
            events[target][seq] = t
            if kind in ("reassemble", "bg_rx"):
                role = int(kind == "bg_rx")
                received[slot, role] += amount if role == 0 else amount + 30
        elif kind == "plan":
            events[kind][seq] = amount
        elif kind in ("dci_new", "dci_retx", "prb_new", "prb_retx"):
            g = grants.setdefault((slot, site), {})
            check(kind not in g, (where, slot, site, "duplicate grant"))
            g[kind] = amount
            if kind.startswith("dci"):
                g[kind.replace("dci", "mcs")] = seq
            else:
                cell_prbs[slot] += amount
        elif kind == "loan" and site == 1:
            events["loans"].append(seq)
            enabled_at[seq] = t
        elif kind in ("gate", "decision", "switch", "retired_rx"):
            check(kind not in details, (where, kind, "duplicate control event"))
            details[kind] = (t, seq, amount)
            if kind == "gate":
                events["gate"] = seq
                check(amount == queue_total, (where, "gate vs reconstructed queue"))
                if trajectory:
                    queue_buckets[slot]["gate_packets"] = len(queued)
        elif kind in ("request", "retired"):
            events["request_bytes" if kind == "request" else "reply"] += amount
        elif kind == "ing":
            check(seq not in first_ingress and seq in events["tx"], (where, seq, "ingress"))
            check(not events["tx"][seq][1] and events["tx"][seq][0] <= t, (where, seq, "release"))
            first_ingress[seq] = t
            queued[seq] = amount
            queue_total += amount
            if trajectory:
                queue_buckets[slot]["ingress"] += amount
        elif kind in ("piece", "drop"):
            check(seq in queued, (where, seq, "service/drop without enqueue"))
            removed = queued[seq] if kind == "drop" else amount
            check(0 < removed <= queued[seq], (where, seq, "queue underflow"))
            queued[seq] -= removed
            queue_total -= removed
            if queued[seq] == 0:
                del queued[seq]
            if kind == "drop":
                drops.add(seq)
            else:
                submissions[slot]["piece"] += amount
            if trajectory:
                queue_buckets[slot][kind] += removed
        elif kind in ("pdu", "overhead"):
            submissions[slot][kind] += amount
        if trajectory and kind in ("ing", "piece", "drop"):
            queue_buckets[slot]["bytes"] = queue_total
            queue_buckets[slot]["packets"] = len(queued)

    check(details["switch"][0] == SWITCH_NS, (where, "unexpected switch"))
    check(all(t >= first_ingress[i] for i, t in events["rx"].items()), (where, "early reception"))
    check(all(t >= events["bg_tx"][i] for i, t in events["bg_rx"].items()),
          (where, "early bg reception"))
    check(max(cell_prbs.values(), default=0) <= 50, (where, "cell PRB budget"))
    for slot, amounts in submissions.items():
        check(amounts["piece"] + amounts["overhead"] == amounts["pdu"],
              (where, slot, "RLC segmentation"))
        check(amounts["pdu"] <= grants.get((slot, 0), {}).get("dci_new", 0),
              (where, slot, "RLC PDU exceeds new TBS"))

    stats = summarize(events)
    check(stats["offered"] == sum(events["plan"].values()), (where, "offer count"))
    check(details["decision"][2] == details["gate"][2], (where, "gate queue snapshot"))
    inherited = {i for i, (t, _) in events["tx"].items() if t < SWITCH_NS}
    new = events["tx"].keys() - inherited
    scored_inherited = {i for i in inherited if events["tx"][i][0] >= AUDIT_START * MS}
    last = max((i for i in inherited if not events["tx"][i][1]),
               key=lambda i: (events["tx"][i][0], i))
    last_deadline = events["tx"][last][0] + DEADLINE_NS
    expiry_tti = (last_deadline + 10) // MS + 1
    timely = {
        "inherited": stats["old336_timely"],
        "inherited_scored": scored_inherited & stats["old336_timely"],
        "new": new - stats["post_late"],
        "competitor": stats["bg_timely"],
    }
    offered = {
        "inherited": inherited,
        "inherited_scored": scored_inherited,
        "new": new,
        "competitor": {i for i, t in events["bg_tx"].items() if AUDIT_START * MS <= t < 388 * MS},
    }
    check(len(timely["inherited_scored"]) + len(timely["new"]) == stats["offered"] - stats["late"],
          (where, "protected score decomposition"))
    check(all(met <= offered[k] for k, met in timely.items()), (where, "timely IDs"))
    first = stats["first_loan"]
    starts = [s for s in enabled_at if borrowed(grants, s, True)]
    first_actual = min(starts, default=None)
    delay = (enabled_at[first] - last_deadline) if first is not None else None
    actual_delay = (enabled_at[first_actual] - last_deadline) if first_actual is not None else None
    episode = dict(
        counts={k: {"offered": len(ids), "met": len(timely[k])} for k, ids in offered.items()},
        protected_offered=stats["offered"], protected_met=stats["offered"] - stats["late"],
        declined_protected=stats["declined"], rlc_dropped_protected=len(drops),
        compliant=stats["compliant"], gate_open=stats["gate"] == 1,
        gate_snapshot_bytes=details["gate"][2], switch_ns=details["switch"][0],
        first_lending_enabled_tti_ms=first, first_actual_lending_tti_ms=first_actual,
        enabled_lending_ttis=len(enabled_at), actual_lending_ttis=len(starts),
        full_rbg_lent=sum(borrowed(grants, s, True) for s in starts),
        last_admitted_inherited_id=last, last_admitted_inherited_deadline_ns=last_deadline,
        last_admitted_inherited_reassembly_ns=events["rx"].get(last),
        last_admitted_inherited_met=last in timely["inherited"],
        discrete_expiry_tti_ms=expiry_tti, first_enable_minus_last_deadline_ns=delay,
        first_actual_minus_last_deadline_ns=actual_delay,
        receiver_reply_ns=details.get("retired_rx", (None,))[0],
        raw_sha256=digest, audit_data_events_sha256=data_hash.hexdigest(),
    )
    return episode, offered, timely, grants, submissions, received, enabled_at, queue_buckets


def borrowed(grants, slot, enabled):
    if not enabled:
        return 0
    rival = grants.get((slot, 1), {}).get("prb_new", 0)
    target = grants.get((slot, 0), {}).get("prb_new", 0)
    if not rival or not target:
        return 0
    # Both UEs have new DCIs, so neither is allocated a HARQ retry in this TTI.
    # The 17 groups start at floor(17/2) each. A partial group still counts as one.
    rival_groups = (rival + 2) // 3
    target_groups = (target + 2) // 3
    check(target_groups + rival_groups in (16, 17) and 1 <= rival_groups <= 8,
          (slot, target, rival, "invalid simultaneous RR grant"))
    return 8 - rival_groups


def tti_rows(meta, grants, submissions, received, enabled_at):
    for slot in range(TTI_START, TTI_END):
        enabled = slot in enabled_at
        transferred = borrowed(grants, slot, enabled)
        for role, name in enumerate(("protected", "competitor")):
            g = grants.get((slot, role), {})
            new, retry = g.get("dci_new", 0), g.get("dci_retx", 0)
            actual = submissions.get(slot, {})
            sdu = actual.get("piece", 0) if role == 0 else None
            pdu = actual.get("pdu", 0) if role == 0 else None
            unused = new - pdu if role == 0 else None
            delivered = received[slot, role]
            yield (meta["id"], meta["arm"], slot, name, g.get("prb_new", 0),
                   g.get("prb_retx", 0), new, retry, g.get("mcs_new"), g.get("mcs_retx"),
                   sdu, pdu, unused, delivered, int(enabled), transferred)


def queue_rows(panel, meta, queue, snapshot):
    base = (panel,) + tuple(meta[k] for k in ("id", "run", *COORDINATE, "arm"))
    pending_bytes = pending_packets = 0
    for slot in range(TTI_START, 381):
        event = queue[slot]
        pending_bytes = event.get("bytes", pending_bytes)
        pending_packets = event.get("packets", pending_packets)
        if slot == 320:
            yield (*base, slot, 320 * MS + 100, "native_gate_snapshot", snapshot,
                   event["gate_packets"], None, None, None)
        if 310 <= slot < 380:
            yield (*base, slot, (slot + 1) * MS - 1, "end_tti",
                   pending_bytes, pending_packets, event["ingress"], event["piece"], event["drop"])


def check_saved(meta, episode, stats, offered, timely):
    expected = {
        "offered": episode["protected_offered"],
        "late": episode["protected_offered"] - episode["protected_met"],
        "declined": episode["declined_protected"], "compliant": episode["compliant"],
        "first_loan": episode["first_lending_enabled_tti_ms"],
        "last_old_deadline_ns": episode["last_admitted_inherited_deadline_ns"],
        "radio_open": episode["gate_open"], "t_switch": episode["switch_ns"],
        "reported_at": episode["receiver_reply_ns"],
        "old_336": sorted(offered["inherited"] - timely["inherited"]),
        "bg_late": len(offered["competitor"] - timely["competitor"]),
        "id": meta["id"], "arm": meta["arm"], "run": meta["run"],
    }
    for key, value in expected.items():
        check(stats[key] == value, (meta["path"], key, stats[key], value))


def reversals(timely, base_timely):
    return {k: {"met_to_late": len(base - timely[k]), "late_to_met": len(timely[k] - base)}
            for k, base in base_timely.items()}


def aggregate(episodes):
    return {
        "episodes": len(episodes),
        "compliant_episodes": sum(e["compliant"] for e in episodes),
        "protected_offered": sum(e["protected_offered"] for e in episodes),
        "protected_met": sum(e["protected_met"] for e in episodes),
        "declined_protected": sum(e["declined_protected"] for e in episodes),
        "rlc_dropped_protected": sum(e["rlc_dropped_protected"] for e in episodes),
        "class_counts": {k: dict(sum_counters(e["counts"][k] for e in episodes))
                         for k in episodes[0]["counts"]},
        "reversals_vs_incumbent": {
            k: dict(sum_counters(e["reversals_vs_incumbent"][k] for e in episodes))
            for k in episodes[0]["counts"]
        },
        "compliance_wins_vs_incumbent": sum(e["compliance_delta"] == 1 for e in episodes),
        "compliance_losses_vs_incumbent": sum(e["compliance_delta"] == -1 for e in episodes),
        "gate_open_episodes": sum(e["gate_open"] for e in episodes),
        "lending_enabled_episodes": sum(e["enabled_lending_ttis"] > 0 for e in episodes),
        "actual_lending_episodes": sum(e["actual_lending_ttis"] > 0 for e in episodes),
        "full_rbg_lent": sum(e["full_rbg_lent"] for e in episodes),
        "first_enabled_histogram_ms": dict(sorted(Counter(
            e["first_lending_enabled_tti_ms"] for e in episodes if e["enabled_lending_ttis"]
        ).items())),
        "first_actual_histogram_ms": dict(sorted(Counter(
            e["first_actual_lending_tti_ms"] for e in episodes if e["actual_lending_ttis"]
        ).items())),
    }


def sum_counters(items):
    total = Counter()
    for item in items:
        total.update(item)
    return total


def byte_summary(values, ue):
    row = dict(values)
    new = row["new_tbs_B"]
    row["rx_to_new_tbs_ratio"] = row["received_rlc_sdu_bytes_B"] / new if new else None
    row["one_minus_rx_to_new_tbs_ratio"] = 1 - row["rx_to_new_tbs_ratio"] if new else None
    if ue == "protected":
        row["unused_new_grant_share"] = row["unused_new_grant_B"] / new if new else None
    else:
        row.update(new_rlc_sdu_bytes_submitted_B=None, new_rlc_pdu_bytes_submitted_B=None,
                   unused_new_grant_B=None, unused_new_grant_share=None)
    return row


def paired_info(by_case):
    groups = defaultdict(list)
    for case, episodes in by_case.items():
        incumbent = episodes["radio3_now"]
        groups[tuple(incumbent[k] for k in COORDINATE)].append(incumbent)
    data_same = [case for case, eps in by_case.items()
                 if len({e["audit_data_events_sha256"] for e in eps.values()}) == 1]
    full_same = [case for case, eps in by_case.items()
                 if len({e["raw_sha256"] for e in eps.values()}) == 1]
    gate_open = [case for case, eps in by_case.items() if eps["radio3_now"]["gate_open"]]
    active = [case for case, eps in by_case.items() if any(e["actual_lending_ttis"] for e in eps.values())]
    coord = lambda case: tuple(by_case[case]["radio3_now"][k] for k in COORDINATE)
    return dict(
        matched_cases=len(by_case), coordinates=len(groups),
        gate_open_case_ids=sorted(gate_open), gate_closed_cases=len(by_case) - len(gate_open),
        all_arms_identical_full_csv_case_ids=sorted(full_same),
        all_arms_identical_audit_data_events_case_ids=sorted(data_same),
        gate_closed_identical_audit_data_events=sum(i not in gate_open for i in data_same),
        audit_data_distinct_cases=len(by_case) - len(data_same),
        audit_data_distinct_coordinates=len({coord(i) for i in by_case if i not in data_same}),
        actual_lending_case_ids=sorted(active), actual_lending_coordinates=len({coord(i) for i in active}),
        repeated_coordinates_stable_incumbent_compliance=sum(
            len(reps) > 1 and len({r["compliant"] for r in reps}) == 1 for reps in groups.values()),
        repeated_coordinates=sum(len(reps) > 1 for reps in groups.values()),
    )


def process_panel(panel, out, queue_writer):
    folder = SOURCE / panel
    manifest, digest, saved = read_manifest(folder)
    by_case = defaultdict(dict)
    by_arm = defaultdict(list)
    by_bytes = defaultdict(Counter)
    profiles = defaultdict(Counter)
    baselines = {}
    tti_relative = f"tti/{panel}.csv.gz"
    tti_path = out / tti_relative
    tti_path.parent.mkdir(exist_ok=True)
    temporary = tti_path.with_suffix(".tmp")
    with temporary.open("wb") as sink, gzip.GzipFile(filename="", fileobj=sink, mode="wb", mtime=0) as zipped:
        with io.TextIOWrapper(zipped, encoding="utf-8", newline="") as db:
            writer = csv.writer(db)
            writer.writerow(TTI_FIELDS)
            # Baselines first, so only incumbent packet sets need to survive a trace.
            for meta in sorted(manifest, key=lambda m: (m["id"], m["arm"] != "radio3_now", m["arm"])):
                case, arm = meta["id"], meta["arm"]
                check(arm not in by_case[case], (panel, case, arm, "duplicate case/arm"))
                trajectory = (panel.startswith("truth_") and meta["rep"] == 0 and meta["distance"] == 120
                              and (meta["background"], meta["prefill"], meta["rate"])
                              in {(0, 2, 5), (1, 2, 5), (0, 2, 4), (0, 0, 5)}
                              and arm in {"radio3_now", "fixed332", "timed340_g4",
                                          "expiry_g4", "ack1000_g4_r16"})
                ep, offered, met, grants, submissions, received, enabled, queue = scan_trace(
                    folder, meta, trajectory)
                check_saved(meta, ep, saved[case, arm], offered, met)
                ep.update({k: v for k, v in meta.items() if k != "sha256"})
                if arm == "radio3_now":
                    baselines[case] = offered, met, ep["compliant"]
                ref_offered, ref_met, ref_compliant = baselines[case]
                check(offered == ref_offered, (panel, case, arm, "unmatched offered IDs"))
                ep["reversals_vs_incumbent"] = reversals(met, ref_met)
                ep["compliance_delta"] = int(ep["compliant"]) - int(ref_compliant)
                by_case[case][arm] = ep
                by_arm[arm].append(ep)
                for tti in tti_rows(meta, grants, submissions, received, enabled):
                    writer.writerow(tti)
                    if AUDIT_START <= tti[2] < AUDIT_END:
                        values = {TTI_FIELDS[i]: tti[i] for i in (4, 5, 6, 7, 10, 11, 12, 13)
                                  if tti[i] is not None}
                        by_bytes[arm, tti[3]].update(values)
                        if arm == "radio3_now":
                            profiles[meta["background"], tti[3]].update(values)
                if trajectory:
                    queue_writer.writerows(queue_rows(panel, meta, queue, ep["gate_snapshot_bytes"]))
    temporary.replace(tti_path)
    check(all(set(eps) == by_arm.keys() for eps in by_case.values()), (panel, "arm pairing"))
    arms = {}
    for arm, episodes in by_arm.items():
        arms[arm] = aggregate(episodes)
        arms[arm]["bytes_tti_320_368"] = {
            ue: byte_summary(by_bytes[arm, ue], ue) for ue in ("protected", "competitor")}
        arms[arm]["episodes_detail"] = episodes
    match = paired_info(by_case)
    print(f"PASS {panel}: {len(manifest)} raw SHA256 and saved scores, "
          f"{match['matched_cases']} paired cases, {len(match['actual_lending_case_ids'])} with actual lending",
          flush=True)
    return dict(kind=PANELS[panel], channel=manifest[0]["channel"], manifest_sha256=digest,
                tti_csv_gz=tti_relative, paired=match, arms=arms,
                incumbent_bytes_by_competitor_profile={
                    bg: {ue: byte_summary(profiles[bg, ue], ue)
                         for ue in ("protected", "competitor")} for bg in (0, 1)})


def verify_audit(reference):
    panels = reference["panels"]
    truth_names = ("truth_epa", "truth_eva")
    audit_gate = json.loads((AUDIT / "competitor_and_gate.json").read_text())
    audit_truth = json.loads((AUDIT / "rescore_receiver.json").read_text())
    audit_mac = json.loads((AUDIT / "rescore_mac_confirm.json").read_text())
    for name in (*truth_names, "mac_confirm"):
        audit = audit_mac if name == "mac_confirm" else audit_truth
        for arm, a in panels[name]["arms"].items():
            expected = audit[name][arm]
            rv = a["reversals_vs_incumbent"]
            actual = dict(n=a["episodes"], offered=a["protected_offered"],
                          compliant=a["compliant_episodes"], misses=a["protected_offered"] - a["protected_met"],
                          inherited_reversal=rv["inherited"]["met_to_late"],
                          inherited_recovery=rv["inherited"]["late_to_met"],
                          competing_reversal=rv["competitor"]["met_to_late"],
                          competing_recovery=rv["competitor"]["late_to_met"],
                          first_loan_n=a["lending_enabled_episodes"])
            check(all(expected[k] == v for k, v in actual.items()), (name, arm, "audit published totals"))
        if name in truth_names:
            panel = panels[name]
            check(panel["paired"]["gate_closed_identical_audit_data_events"] ==
                  audit_gate[name]["gate_closed_all_arms_identical_data_events"], (name, "audit identity"))
            episodes = panel["arms"]["ack1000_g4_r16"]["episodes_detail"]
            for profile in (0, 1):
                enabled = [e for e in episodes if e["background"] == profile and e["enabled_lending_ttis"]]
                check(len(enabled) == audit_gate[name]["by_profile"][f"bg{profile}"]
                      ["ack1000_gate_open_with_loan"], (name, profile, "audit enable count"))
        print(f"PASS {name}: matched archived independent audit totals", flush=True)
    padding = panels["truth_epa"]["incumbent_bytes_by_competitor_profile"]
    for bg, tbs, rx in ((0, 8553492, 4121280), (1, 8560440, 6774460)):
        check(padding[bg]["competitor"]["new_tbs_B"] == tbs and
              padding[bg]["competitor"]["received_rlc_sdu_bytes_B"] == rx,
              ("archived competitor_padding.txt", bg))
    witnesses = []
    for name in truth_names:
        ep = panels[name]["arms"]["ack1000_g4_r16"]["episodes_detail"]
        subset = [e for e in ep if e["rate"] == 5 and e["actual_lending_ttis"]]
        witnesses.extend({"panel": name, **{k: e[k] for k in (
            "id", "run", "first_lending_enabled_tti_ms", "first_actual_lending_tti_ms",
            "last_admitted_inherited_deadline_ns", "last_admitted_inherited_reassembly_ns",
            "last_admitted_inherited_met", "discrete_expiry_tti_ms", "receiver_reply_ns",
        )}} for e in subset)
    check(len(witnesses) == 18 and all(e["first_lending_enabled_tti_ms"] == 348 for e in witnesses),
          "18/18 first enable at 348 ms")
    reference["v5_anchors"] = {
        "truth_epa_incumbent_competitor_window_320_368": {bg: p["competitor"] for bg, p in padding.items()},
        "truth_rate5_ack1ms_with_actual_lending": witnesses,
        "pooled_truth_matched_cases": sum(panels[n]["paired"]["matched_cases"] for n in truth_names),
        "pooled_truth_identical_audit_data_events": sum(
            len(panels[n]["paired"]["all_arms_identical_audit_data_events_case_ids"]) for n in truth_names),
        "pooled_truth_identical_full_csv": sum(
            len(panels[n]["paired"]["all_arms_identical_full_csv_case_ids"]) for n in truth_names),
    }
    print("PASS archived padding numerators/denominators and 18/18 rate-5 first enabling times", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=OUT)
    args = parser.parse_args()
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    reference = {
        "study": "M3 saved-trace re-analysis, Doan Van Tai, 2026-12-08",
        "raw_source": str(SOURCE), "audit_source": str(AUDIT),
        "time_units": {"TTI_ms": 1, "packet_deadline_ns": DEADLINE_NS},
        "windows_half_open_ms": {"protected_sla": [320, 368], "competitor_deadlines": [320, 388],
                                 "byte_aggregate": [320, 368], "tti": [220, 460]},
        "definitions": {
            "inherited": "All protected offers released before actual switch 336000100 ns, including warm-up/prefill.",
            "inherited_scored": "Inherited offers in the protected SLA window, including declines.",
            "new": "Protected offers released from switch onward, including declines.",
            "deadline_met": "Reception no later than release plus 12 ms; protected RLC reassembly, competitor UDP RX.",
            "compliance": "At most 5% misses among protected offers at [320,368) ms, including declines.",
            "first_lending_enabled": "First loan event with site=1; action check occurs 10 ns before TTI.",
            "first_actual_lending": "Inferred from two new DCIs in an enabled TTI and competitor grant below eight groups.",
            "used_bytes": "Protected tagged SDU and RLC PDU bytes at new MAC submission; competitor payload utilization unavailable at MAC.",
            "received_bytes": "Per wall-clock TTI: protected reassemble size, competitor bg_rx UDP bytes plus 30 B IP/UDP/PDCP.",
            "unused_new_grant_B": "New TBS minus submitted protected RLC PDU bytes, including any unfilled grant; not a PHY padding trace.",
            "rx_to_new_tbs_ratio": "Receipt bytes / new TBS in the same window; proxy mixes distinct pipeline stages and excludes retx TBS.",
            "identical_data_events": "All ordered rows of DATA_KINDS from competitor_and_gate.py, excluding control events.",
        },
        "panels": {},
    }
    queue_path = out / "queue_trajectories.csv"
    with queue_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(QUEUE_FIELDS)
        for panel in PANELS:
            reference["panels"][panel] = process_panel(panel, out, writer)
            f.flush()
            dump_json(out / "reference.json", reference)
    verify_audit(reference)
    dump_json(out / "reference.json", reference)
    from present_reference import present
    present(reference, out)


if __name__ == "__main__":
    main()
