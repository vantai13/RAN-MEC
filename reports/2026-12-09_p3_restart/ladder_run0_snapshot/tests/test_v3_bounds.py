from dataclasses import replace

from p3m.config import old_scenario, xr_scenario
from p3m.frontier import evaluate
from p3m.metrics import score
from p3m.policies import RR, STOCK, Spec
from p3m.sim import Episode


def v3():
    checks = {"episodes": 0, "policy_episodes": 0, "capacity_slots": 0,
              "serve_events": 0, "oracle_violations": 0, "arrival_violations": 0}
    configurations = [old_scenario(5), replace(old_scenario(4), harq=True),
                      xr_scenario("G2", 2), xr_scenario("G3", 1)]
    for spec, seed in zip(configurations, (7901, 7902, 7903, 7904), strict=True):
        episode = Episode.build(spec, seed)
        warm = episode.warmup(STOCK, log=True)
        rows = []
        checks["episodes"] += 1
        for policy in (STOCK, RR, Spec("PF", "PF"), Spec("MW", "MW"), Spec("EDF", "EDF"),
                       Spec("SMEC", "SMEC"), Spec("EDF-drop", "EDF-drop"),
                       Spec("MPC", "MPC", horizon=12, period=6),
                       replace(STOCK, loan="receiver")):
            result = episode.run(policy, incumbent=STOCK, log=True, warm=warm)
            checks["policy_episodes"] += 1
            checks["capacity_slots"] += result.capacity_checks
            rows.append(score(episode, result))
            for t, kind, i, _ in result.events:
                if kind == "serve":
                    checks["serve_events"] += 1
                    checks["arrival_violations"] += t < episode.packets[i].arrival
        evaluate(episode, rows, incumbent=STOCK, warm=warm)
        checks["oracle_violations"] += sum(row["oracle_violation"] for row in rows)
    return checks


def test_v3_bounds():
    report = v3()
    assert report["oracle_violations"] == report["arrival_violations"] == 0
