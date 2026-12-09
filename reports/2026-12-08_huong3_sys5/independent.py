#!/usr/bin/env python3
"""Independently reconstruct SYS5 policy outcomes from manifested native traces."""

import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
import csv
import hashlib
import json
from math import comb
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MS = 1_000_000
US = 1_000
DEADLINE = 12 * MS
MOVES = (336, 340, 344)
ARMS = ("inc0", "inc4", "inc8", "loan0", "loan4", "loan8", "stay")
TRACE_FIELDS = ("t_ns", "seq", "site", "rnti", "bytes")


@dataclass
class Outcome:
    offered: int
    missed: set
    old_missed: set
    rival_missed: set
    shutdown: int
    cutover: int | None
    prb: dict
    prb_all: dict
    cpu_total_us: int
    cpu_all_us: int
    app_workload: dict
    rival_workload: dict
    exogenous_edge: list
    prefix: list

    @property
    def sla(self):
        return 20 * len(self.missed) <= self.offered

    def record(self):
        return {
            "offered": self.offered,
            "sla": self.sla,
            "missed": sorted(self.missed),
            "old_missed": sorted(self.old_missed),
            "rival_missed": sorted(self.rival_missed),
            "shutdown": self.shutdown,
            "cutover": self.cutover,
            "prb_slot_320_388": self.prb,
            "prb_slot_all": self.prb_all,
            "cpu_total_us_320_368": self.cpu_total_us,
            "cpu_total_us_all": self.cpu_all_us,
        }


def sha256(body):
    return hashlib.sha256(body).hexdigest()


def read_manifest(panel):
    manifest = panel / "manifest.json"
    body = manifest.read_bytes()
    receipt = panel / "manifest.sha256"
    if receipt.exists():
        assert receipt.read_text().split()[0] == sha256(body), manifest
    raw = json.loads(body)
    rows = raw.get("rows") if isinstance(raw, dict) else raw
    assert rows and isinstance(rows, list), manifest
    return rows, receipt.exists()


def record_unique(events, name, event, path):
    time, identity, site, rnti, size = event
    assert identity not in events[name], (path, name, identity)
    events[name][identity] = (time, site, rnti, size)


def check_edge_reservations(queue_events, record, events, path):
    cpu_free = [0, 0]
    egress_free = [0, 0]
    slot_egress = record["wire"]
    packets_at_exit = events["tx"] | events["shutdown_drop"]
    for name, (time, identity, site, aux, size) in queue_events:
        assert site in (0, 1), (path, name, identity, site)
        if name == "cpu_bg":
            cpu_free[site] = max(time, cpu_free[site]) + size * US
        elif name == "wire_bg":
            egress_free[site] = max(time, egress_free[site]) + size * US
        elif name == "app":
            start = max(time, cpu_free[site])
            assert events["cpu_start"][identity][0] == start, (path, identity, "cpu_start")
            cpu_free[site] = start + size * US
            assert events["cpu_done"][identity][0] == cpu_free[site], (path, identity, "cpu_done")
        elif name == "cpu_done":
            egress_free[site] = max(time, egress_free[site]) + slot_egress[site] * US
            assert packets_at_exit[identity][0] == egress_free[site], (path, identity, "egress")
        elif name == "edge_state":
            expected = (max(0, cpu_free[site] - time), max(0, egress_free[site] - time))
            assert (aux, size) == expected, (path, site, "snapshot", expected)


def parse(panel, arm, record):
    path = panel / record["path"]
    if not path.exists():
        path = ROOT / record["path"]
    body = path.read_bytes()
    assert sha256(body) == record["sha256"], path

    packet_kinds = {"app", "cpu_start", "cpu_done", "tx", "shutdown_drop",
                    "ing", "reassemble", "rx", "bg_tx", "bg_rx"}
    events = defaultdict(dict)
    exogenous_edge = []
    queue_events = []
    pre_cutover = []
    switches = []
    snapshots = {}
    prbs = defaultdict(int)
    rival = Counter()
    total_prb = Counter()
    target_borrowed = defaultdict(list)
    for row in csv.DictReader(body.decode().splitlines()):
        name = row["kind"]
        event = tuple(int(row[field]) for field in TRACE_FIELDS)
        time, identity, site, rnti, size = event
        if time <= MOVES[0] * MS and name != "loan":
            pre_cutover.append((name, event))
        if name in ("cpu_bg", "wire_bg", "app", "cpu_done", "edge_state"):
            queue_events.append((name, event))
        if name in packet_kinds:
            record_unique(events, name, event, path)
        elif name in {"cpu_bg", "wire_bg"}:
            exogenous_edge.append((name, event))
        elif name == "switch":
            switches.append(event)
        elif name == "edge_state":
            assert site not in snapshots and time == MOVES[0] * MS, path
            snapshots[site] = (rnti, size)
        elif name in {"prb_new", "prb_retx"}:
            prbs[time] += size
            total_prb[site] += size
            if 320 * MS <= time < 388 * MS:
                rival[site] += size
        elif name == "applied":
            target_borrowed[time].append((identity, site, rnti, size))
        elif name == "loan":
            assert site in {0, 1} and (not site or 356 <= identity < 368), path

    assert set(snapshots) == {0, 1}, path
    assert prbs and max(prbs.values()) <= 50, path
    if arm == "stay":
        cutover = None
        assert not switches, path
    else:
        delay = int(arm.removeprefix("inc").removeprefix("loan"))
        cutover = MOVES[0] + delay
        assert cutover in MOVES and len(switches) == 1, path
        assert switches[0] == (cutover * MS + 100, cutover, 1, 0, delay), path
    assert record.get("cutover") == cutover, (path, cutover)
    if arm.startswith("loan"):
        assert all(356 * MS <= at < 368 * MS for at in target_borrowed), path
        for rows in target_borrowed.values():
            assert len(rows) == 2, (path, rows)
            assert {row[1] for row in rows} == {0, 1}, (path, rows)
            assert rows[0][0] == rows[1][0] and 1 <= rows[0][0] <= 4, (path, rows)
    else:
        assert not target_borrowed, (path, arm)

    app, cpu_start, cpu_done = (events[x] for x in ("app", "cpu_start", "cpu_done"))
    tx, dropped = (events[x] for x in ("tx", "shutdown_drop"))
    ingress, reassembled, udp_rx = (events[x] for x in ("ing", "reassemble", "rx"))
    bg_tx, bg_rx = (events[x] for x in ("bg_tx", "bg_rx"))
    assert app and app.keys() == cpu_start.keys() == cpu_done.keys(), path
    assert set(app) == set(range(len(app))), path
    assert not tx.keys() & dropped.keys() and tx.keys() | dropped.keys() == app.keys(), path
    assert ingress.keys() <= tx.keys() and reassembled.keys() <= ingress.keys(), path
    assert udp_rx.keys() == reassembled.keys() and bg_rx.keys() <= bg_tx.keys(), path
    assert not dropped or cutover is not None, path
    assert cutover is not None or any(row[0] >= 344 * MS for row in app.values()), path

    check_edge_reservations(queue_events, record, events, path)
    for identity, (release, site, _, work) in app.items():
        start, cpu_site, _, start_work = cpu_start[identity]
        finish, done_site, _, done_work = cpu_done[identity]
        send, send_site, _, sent_size = (tx if identity in tx else dropped)[identity]
        assert site == cpu_site == done_site == send_site, (path, identity)
        assert work == start_work == done_work, (path, identity)
        assert release <= start <= finish <= send and finish - start == work * US, (path, identity)
        assert sent_size == 500, (path, identity)
        if cutover is not None:
            assert site == int(release >= cutover * MS + 100), (path, identity)
            assert (identity in dropped) == (site == 0 and send >= 356 * MS), (path, identity)
        else:
            assert site == 0, (path, identity)
        if identity in ingress:
            assert send + record["prop"][site] * US <= ingress[identity][0], (path, identity)
        if identity in reassembled:
            assert ingress[identity][0] <= reassembled[identity][0], (path, identity)
        if identity in udp_rx:
            assert reassembled[identity][0] <= udp_rx[identity][0], (path, identity)

    def misses(releases, arrivals, start, end):
        return {
            i for i, row in releases.items()
            if start <= row[0] < end
            and (i not in arrivals or arrivals[i][0] > row[0] + DEADLINE)
        }

    window = {i for i, row in app.items() if 320 * MS <= row[0] < 368 * MS}
    return Outcome(
        len(window), misses(app, reassembled, 320 * MS, 368 * MS),
        misses(app, reassembled, 0, MOVES[0] * MS),
        misses(bg_tx, bg_rx, 320 * MS, 388 * MS),
        len(dropped), cutover, dict(rival), dict(total_prb),
        sum(app[i][3] for i in window), sum(row[3] for row in app.values()),
        {i: row[0] for i, row in app.items()}, {i: row[0] for i, row in bg_tx.items()},
        exogenous_edge, pre_cutover,
    )


def rank(arm, outcome):
    cutover = outcome.cutover
    assert cutover is not None, arm
    return (not outcome.sla, len(outcome.missed), outcome.shutdown, cutover)


def load_panel(panel):
    records, receipt = read_manifest(panel)
    panels = defaultdict(dict)
    meta = {}
    for record in records:
        case, arm = record["id"], record["arm"]
        assert arm in ARMS and arm not in panels[case], (case, arm)
        dimensions = {key: record[key] for key in
                      ("profile", "channel", "run", "distance", "background", "prefill", "rate")}
        assert meta.setdefault(case, dimensions) == dimensions, case
        panels[case][arm] = parse(panel, arm, record)
    for case, candidates in panels.items():
        assert set(candidates) == set(ARMS), (panel, case, candidates.keys())
        reference = candidates["inc0"]
        for arm, candidate in candidates.items():
            assert reference.app_workload == candidate.app_workload, (case, arm, "offered")
            assert reference.rival_workload == candidate.rival_workload, (case, arm, "rival")
            assert reference.exogenous_edge == candidate.exogenous_edge, (case, arm, "edge")
            assert reference.prefix == candidate.prefix, (case, arm, "prefix")
    assert len({m["run"] for m in meta.values()}) == len(meta), panel
    return panels, meta, receipt


def score_pairs(challengers, baselines):
    pairs = list(zip(challengers, baselines, strict=True))
    wins = sum(a.sla and not b.sla for a, b in pairs)
    losses = sum(b.sla and not a.sla for a, b in pairs)
    n = wins + losses
    return {
        "n": len(pairs),
        "baseline_sla": sum(b.sla for _, b in pairs),
        "challenger_sla": sum(a.sla for a, _ in pairs),
        "wins": wins,
        "losses": losses,
        "pp": 100 * (wins - losses) / len(pairs),
        "p_sign_one_sided": sum(comb(n, i) for i in range(wins, n + 1)) / 2**n,
        "baseline_misses": sum(len(b.missed) for _, b in pairs),
        "challenger_misses": sum(len(a.missed) for a, _ in pairs),
        "baseline_shutdown": sum(b.shutdown for _, b in pairs),
        "challenger_shutdown": sum(a.shutdown for a, _ in pairs),
        "challenger_shutdown_cases": sum(bool(a.shutdown) for a, _ in pairs),
        "compute_service_us": sum(a.cpu_all_us for a, _ in pairs),
        "grant_target_prb_slots": sum(a.prb_all.get(0, 0) for a, _ in pairs),
        "grant_rival_prb_slots": sum(a.prb_all.get(1, 0) for a, _ in pairs),
        "mean_deferral_ms": sum(a.cutover - MOVES[0] for a, _ in pairs) / len(pairs),
        "old_harmed_total": sum(len(a.old_missed - b.old_missed) for a, b in pairs),
        "rival_harmed_total": sum(len(a.rival_missed - b.rival_missed) for a, b in pairs),
    }


def summary(panels, meta):
    scopes = {
        "all": list(panels),
        "heterogeneous": [i for i in panels if meta[i]["profile"] != 0],
        **{f"profile{j}": [i for i in panels if meta[i]["profile"] == j] for j in range(4)},
    }
    output = {}
    for scope, ids in scopes.items():
        if not ids:
            continue
        output[scope] = {}
        for radio in ("inc", "loan"):
            arms = [f"{radio}{offset}" for offset in (0, 4, 8)]
            oracle = [min(arms, key=lambda a: rank(a, panels[i][a])) for i in ids]
            actual = [panels[i][arm] for i, arm in zip(ids, oracle, strict=True)]
            output[scope][radio] = {
                "oracle_choices": dict(sorted(Counter(oracle).items())),
                "oracle_vs_static": {a: score_pairs(actual, [panels[i][a] for i in ids]) for a in arms},
                "mixed_candidate_sla": sum(len({panels[i][a].sla for a in arms}) > 1 for i in ids),
            }
    return output


def match_delivered_candidates(panel, native):
    path = panel / "candidate_outcomes.json"
    if not path.exists():
        return 0
    count = set()
    for candidate in json.loads(path.read_text()):
        case, arm = candidate["id"], candidate["arm"]
        rebuilt = native[case][arm]
        assert (case, arm) not in count, (case, arm)
        count.add((case, arm))
        pairs = (
            (rebuilt.offered, candidate["offer"]),
            (sorted(rebuilt.missed), candidate["late"]),
            (sorted(rebuilt.old_missed), candidate["old"]),
            (sorted(rebuilt.rival_missed), candidate["rival"]),
            (rebuilt.shutdown, len(candidate["drop"])),
            (rebuilt.cutover, candidate["cutover"]),
            (rebuilt.cpu_all_us, candidate["cpu_used_us"]),
            (rebuilt.prb_all.get(0, 0), candidate["prb_target"]),
            (rebuilt.prb_all.get(1, 0), candidate["prb_rival"]),
        )
        assert all(a == b for a, b in pairs), (path, case, arm, pairs)
    assert len(count) == sum(map(len, native.values())), path
    return len(count)


def check_decision_metrics(native, pairs, delivered, baseline):
    policies = set(delivered)
    pairs = list(pairs)
    assert pairs, baseline
    rebuilt = {}
    comparisons = {
        "n": "n", "challenger_sla": "compliant", "challenger_misses": "misses",
        "wins": "wins", "losses": "losses", "pp": "pp", "p_sign_one_sided": "p",
        "old_harmed_total": "old_harm", "rival_harmed_total": "rival_harm",
        "challenger_shutdown": "shutdown_drops", "challenger_shutdown_cases": "shutdown_cases",
        "compute_service_us": "compute_service_us", "grant_target_prb_slots": "grant_target_prb_slots",
        "grant_rival_prb_slots": "grant_rival_prb_slots", "mean_deferral_ms": "mean_deferral_ms",
    }
    for policy in sorted(policies):
        arms = [native[p["id"]][p["arms"][policy]] for p in pairs]
        refs = [native[p["id"]][p["arms"][baseline]] for p in pairs]
        outcomes = score_pairs(arms, refs)
        result = delivered[policy]
        for source, destination in comparisons.items():
            assert abs(outcomes[source] - result[destination]) < 1e-9, (
                baseline, policy, destination, outcomes[source], result[destination])
        counts = dict(Counter(str(arm.cutover) for arm in arms))
        assert counts == result["choices"], (policy, baseline)
        rebuilt[policy] = outcomes
    return rebuilt


def check_decisions(panel, native, meta):
    path = panel / "decisions.json"
    if not path.exists():
        return {}
    choices = json.loads(path.read_text())
    assert set(choices) == {"inc", "loan"}, path
    checked = {}
    for radio, info in choices.items():
        pairs = info["pairs"]
        seen = set()
        for pair in pairs:
            case = pair["id"]
            assert case not in seen, (path, case)
            seen.add(case)
            assert pair["profile"] == meta[case]["profile"], (path, case)
            assert pair["channel"] == meta[case]["channel"], (path, case)
            assert all(p in (f"{radio}0", f"{radio}4", f"{radio}8")
                       for p in pair["arms"].values()), (path, case)
            assert pair["arms"]["oracle"] == min(
                (f"{radio}{offset}" for offset in (0, 4, 8)),
                key=lambda a: rank(a, native[case][a])), (path, case)
        assert seen == set(native), path
        hetero = [p for p in pairs if p["profile"] != 0]
        checked[radio] = {
            "strongest_simple_on_dev": info["strong"],
            "strongest_local_on_dev": info["local"],
            "hetero_vs_strongest_simple": check_decision_metrics(native, hetero, info["hetero"], info["strong"]),
            "hetero_vs_strongest_local": check_decision_metrics(native, hetero, info["vs_local"], info["local"]),
            "profile_vs_strongest_simple": {
                profile: check_decision_metrics(
                    native, (p for p in pairs if p["profile"] == int(profile)),
                    summary, info["strong"])
                for profile, summary in info["profiles"].items()
            },
        }
    return checked


def check_static_training(dev_native, dev_meta, dev_decisions, selected):
    policy_order = ("static", "context_fixed", "edge", "ran", "additive", "joint")
    for radio, details in selected.items():
        arms = [f"{radio}{offset}" for offset in (0, 4, 8)]

        def strongest(cases):
            return min(arms, key=lambda arm: (
                -sum(dev_native[case][arm].sla for case in cases),
                sum(len(dev_native[case][arm].missed) for case in cases),
                dev_native[cases[0]][arm].cutover,
            ))

        static = strongest(list(dev_native))
        contexts = {
            (profile, fad): strongest([
                i for i, row in dev_meta.items() if (row["profile"], row["channel"]) == (profile, fad)
            ])
            for profile, fad in {(row["profile"], row["channel"]) for row in dev_meta.values()}
        }
        train_pairs = [p for p in dev_decisions[radio]["pairs"] if p["profile"] != 0]
        metrics = check_decision_metrics(
            dev_native, train_pairs, details["train_metrics"], "static")
        order = lambda p: (-metrics[p]["challenger_sla"], metrics[p]["challenger_misses"],
                           policy_order.index(p))
        assert details["strong"] == min(policy_order, key=order), radio
        assert details["local"] == min(policy_order[:-1], key=order), radio
        for pair in details["pairs"]:
            assert pair["arms"]["static"] == static, (radio, pair["id"])
            assert pair["arms"]["context_fixed"] == contexts[pair["profile"], pair["channel"]], (
                radio, pair["id"], "calibration")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("panels", nargs="+", type=Path)
    parser.add_argument("--output", type=Path, default=ROOT / "independent.json")
    opts = parser.parse_args()
    result = {}
    dev_reference = None
    for directory in opts.panels:
        panel = directory if directory.is_absolute() else ROOT / directory
        panels, meta, receipt = load_panel(panel)
        summary_path = panel / "decisions.json"
        checked_calibration = False
        if panel.name == "dev" and summary_path.exists():
            dev_reference = panels, meta, json.loads(summary_path.read_text())
        if dev_reference is not None and summary_path.exists():
            selected = json.loads(summary_path.read_text())
            check_static_training(*dev_reference, selected)
            checked_calibration = True
        result[panel.name] = {
            "manifest_hash_checked": receipt,
            "static_and_baseline_selection_recomputed_from_dev": checked_calibration,
            "independent_trace_hashes": sum(map(len, panels.values())),
            "main_candidate_records_checked": match_delivered_candidates(panel, panels),
            "main_decision_summaries_checked": check_decisions(panel, panels, meta),
            "counts": summary(panels, meta),
            "by_case": {case: {"design": meta[case], "arms": {arm: outcome.record()
                        for arm, outcome in cohort.items()}} for case, cohort in panels.items()},
        }
    with opts.output.open("x") as out:
        json.dump(result, out, indent=2, sort_keys=True)
        out.write("\n")
    for panel, data in result.items():
        print(panel, len(data["by_case"]), "cases,", data["independent_trace_hashes"], "raw hashes and checks PASS")


if __name__ == "__main__":
    main()
