"""Recount saved raw E1/E2 policy rows and verify pilot count bounds."""

from collections import Counter, defaultdict
import json


def read(path):
    return json.loads(path.read_text())


def cross_check(folder):
    overview = {}
    classes = ("inherited", "new", "protected", "competitor", "cell")
    for name, axes in (("E1", ("rate", "background", "artifact")), ("E2", ("load",))):
        fields = (*axes, "split", "policy", "level", "family")
        totals = defaultdict(Counter)
        cases = Counter()
        bounds = Counter()
        trials, slots = 0, 0
        with (folder / f"{name}_episodes.jsonl").open() as handle:
            for line in handle:
                r = json.loads(line)
                trials += 1
                slots += r["capacity_checks"]
                cases[r["case"]] += 1
                point = r["oracle_frontier"][str(r["competitor_met"])]
                assert r["oracle_protected_at_own_competitor"] == point["protected_bound"]
                assert r["cell_met"] <= r["oracle_met"]
                assert r["protected_met"] <= point["protected_bound"]
                assert r["protected_met"] + r["competitor_met"] == r["cell_met"]
                assert r["protected_offered"] + r["competitor_offered"] == r["cell_offered"]
                bounds[point["mode"]] += 1
                if r["case"] == "cutover":
                    totals[tuple(r[k] for k in fields)].update(
                        {f"{k}_{l}": r[f"{k}_{l}"] for k in classes for l in ("met", "offered")})
        persisted = read(folder / f"{name}_summary.json")
        assert len(persisted) == len(totals)
        for r in persisted:
            raw = totals[tuple(r[k] for k in fields)]
            assert all(v == r[k] for k, v in raw.items())
        overview[name] = dict(policy_episodes=trials, capacity_slots=slots, cases=dict(cases),
                              comparison_cells=len(totals), oracle_frontier_modes=dict(bounds))

    pilot = {}
    for path in sorted((folder / "e3_pilot").glob("*.json")):
        obj = read(path)
        checks = 0
        for case, records in obj["cases"].items():
            assert [r["seed"] for r in records if r["split"] == "train"] == obj["train_seeds"]
            assert [r["seed"] for r in records if r["split"] == "test"] == obj["test_seeds"]
            for record in records:
                for policy, row in record["by_policy"].items():
                    assert row["protected_met"] + row["competitor_met"] == row["cell_met"]
                    point = record["oracle"][str(row["competitor_met"])]
                    assert row["protected_met"] <= point["protected_bound"]
                    assert row["cell_met"] <= row["oracle_met"]
                    checks += 1
                    losses = record.get("frame_losses", {}).get(policy)
                    if losses is not None:
                        assert len(losses) == row["cell_offered"] - row["cell_met"]
        pilot[path.name] = checks
    assert len(pilot) == 4
    return {**overview, "pilot_policy_episodes": pilot}
