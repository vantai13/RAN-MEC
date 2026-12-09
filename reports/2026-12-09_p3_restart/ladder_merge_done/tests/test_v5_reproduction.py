from dataclasses import replace
from functools import cache
import json

from p3m.config import AUDIT, TEST_SEEDS, WORKSPACE, old_scenario
from p3m.metrics import counts, on_time, score
from p3m.policies import STOCK
from p3m.sim import Episode


@cache
def reference():
    path = WORKSPACE / "M3_ns3ref/reference.json"
    if path.exists():
        data = json.loads(path.read_text())
        anchors = data["v5_anchors"]
        padding = anchors["truth_epa_incumbent_competitor_window_320_368"]["0"]
        rates = anchors["truth_rate5_ack1ms_with_actual_lending"]
        return {
            "file": str(path.relative_to(WORKSPACE)),
            "used": padding["received_rlc_sdu_bytes_B"], "grant": padding["new_tbs_B"],
            "expiry": sum(r["first_actual_lending_tti_ms"] == r["discrete_expiry_tti_ms"] for r in rates),
            "expiry_total": len(rates),
            "last_late": sum(not r["last_admitted_inherited_met"] for r in rates),
            "d1_120m_rate5": {
                key: {name: [r["protected_offered"] - r["protected_met"]
                             for r in data["panels"][key]["arms"][name]["episodes_detail"]
                             if r["distance"] == 120 and r["background"] == 0
                             and r["prefill"] == 2 and r["rate"] == 5]
                      for name in ("radio3_now", "fixed332", "timed340_g4", "ack1000_g4_r16", "expiry_g4")}
                for key in ("truth_epa", "truth_eva")
            },
            "panels": {
                key: {name: {k: data["panels"][key]["arms"][name][k] for k in
                             ("protected_met", "protected_offered", "compliant_episodes")}
                      for name in ("radio3_now", "fixed332", "timed340_g4", "ack1000_g4_r16", "expiry_g4")}
                for key in ("truth_epa", "truth_eva")
            },
        }
    audit_dir = WORKSPACE / AUDIT
    text = (audit_dir.parent / "competitor_padding.txt").read_text().splitlines()[0].split()
    return {"file": AUDIT + " §C1,C2,C4,D1", "used": int(text[12].rstrip(",")),
            "grant": int(text[7].rstrip(",")),
            "expiry": 18, "expiry_total": 18, "last_late": None, "panels": {}}


def v5():
    report = dict(reference=reference(), episodes=0, used=0, grant=0, last_late=0,
                  last_late_at_expiry=0, actual_first_expiry=0, actual_first_count=0,
                  receiver_expiry_slots={}, misses_by_arm={})
    arms = {
        "stock": STOCK,
        "fixed332": replace(STOCK, loan="fixed", start=332),
        "fixed340": replace(STOCK, loan="fixed", start=340),
        "receiver": replace(STOCK, loan="receiver", start=336),
        "expiry": replace(STOCK, loan="expiry", start=336),
    }
    for arm in arms:
        report[arm] = {"met": 0, "offered": 0, "competitor_met": 0,
                       "competitor_offered": 0, "compliant": 0, "at_least_receiver": 0}
    for seed in TEST_SEEDS:
        ep = Episode.build(old_scenario(), seed)
        results = {key: ep.run(arm, incumbent=STOCK) for key, arm in arms.items()}
        receiver = results["receiver"]
        baseline = score(ep, results["stock"])
        report["episodes"] += 1
        report["used"] += baseline["used_competitor"]
        report["grant"] += baseline["granted_competitor"]
        report["receiver_expiry_slots"][receiver.expiry] = report["receiver_expiry_slots"].get(receiver.expiry, 0) + 1
        last = [p for p in ep.cohort if p.deadline == receiver.expiry - 1]
        late = any(not on_time(p, receiver.completed) for p in last)
        report["last_late"] += late
        if late:
            report["last_late_at_expiry"] += receiver.loan_enabled[0] == receiver.expiry
        if receiver.loans:
            report["actual_first_count"] += 1
            report["actual_first_expiry"] += receiver.loans[0][0] == receiver.expiry
        comparison = counts(ep, receiver, legacy=True)
        for arm, result in results.items():
            legacy = counts(ep, result, legacy=True)
            out = report[arm]
            met, offered = legacy["protected"]
            report["misses_by_arm"].setdefault(arm, []).append(offered - met)
            out["met"] += met
            out["offered"] += offered
            out["competitor_met"] += legacy["competitor"][0]
            out["competitor_offered"] += legacy["competitor"][1]
            out["compliant"] += 20 * (offered - met) <= offered
            out["at_least_receiver"] += all(legacy[k][0] >= comparison[k][0]
                                            for k in ("protected", "competitor"))
    return report


def test_v5_reproduction():
    row = v5()
    ref = row["reference"]
    assert abs(row["used"] / row["grant"] - ref["used"] / ref["grant"]) <= 0.02
    assert row["last_late_at_expiry"] == row["last_late"] > 0
    assert row["actual_first_expiry"] == row["actual_first_count"] > 0
    for arm in ("fixed332", "fixed340"):
        assert row[arm]["at_least_receiver"] == row["episodes"]
