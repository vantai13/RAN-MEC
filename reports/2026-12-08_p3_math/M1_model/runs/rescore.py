"""Recount saved E1/E2 rows independently of scheduler and scoring imports."""

from collections import Counter, defaultdict
import csv
from pathlib import Path
import json


def cross_check(folder: Path):
    checks = {}
    for study, dims in (("E1", ("rate", "background", "artifact")), ("E2", ("load",))):
        sums = defaultdict(Counter)
        seen = set()
        capacities = violations = 0
        fields = tuple(f"{name}_{stat}" for name in ("inherited", "new", "protected", "competitor", "cell")
                       for stat in ("met", "offered"))
        with (folder / f"{study}_episodes.jsonl").open() as file:
            for line in file:
                row = json.loads(line)
                key = tuple(row[k] for k in (*dims, "split", "policy", "level"))
                identity = (*key, row["seed"])
                assert identity not in seen, identity
                seen.add(identity)
                for stat in ("met", "offered"):
                    assert row[f"protected_{stat}"] == row[f"inherited_{stat}"] + row[f"new_{stat}"]
                    assert row[f"cell_{stat}"] == row[f"protected_{stat}"] + row[f"competitor_{stat}"]
                for met, offered in zip(fields[::2], fields[1::2], strict=True):
                    assert 0 <= row[met] <= row[offered]
                expected = 20 * (row["protected_offered"] - row["protected_met"]) <= row["protected_offered"]
                assert row["compliant"] == expected
                violations += row["cell_met"] > row["oracle_met"]
                capacities += row["capacity_checks"]
                sums[key].update({name: row[name] for name in fields})
                sums[key].update(n=1, oracle_met=row["oracle_met"], compliant=int(expected))
        assert not violations
        summary = json.loads((folder / f"{study}_summary.json").read_text())
        for row in summary:
            key = tuple(row[k] for k in (*dims, "split", "policy", "level"))
            expected = sums.pop(key)
            assert all(expected[name] == row[name] for name in expected), key
            assert row["n"] == 20
        assert not sums
        checks[study] = dict(policy_episodes=len(seen), summary_rows=len(summary),
                             capacity_checks=capacities, oracle_violations=violations)
    announcement = folder / "E2_announcement.csv"
    if announcement.exists():
        checks["E2_announcement"] = check_announcement(folder, announcement)
    return checks


def check_announcement(folder, announcement):
    test = {(row["load"], row["policy"]): row
            for row in json.loads((folder / "E2_summary.json").read_text()) if row["split"] == "test"}
    headrooms = json.loads((folder / "E2_headroom.json").read_text())
    for case in headrooms:
        reference = test[case["load"], case["policies"][1]]
        assert case["competitor_met_floor"] == reference["competitor_met"]
        assert case["competitor_offered"] == reference["competitor_offered"]
        assert case["cell_offered"] == reference["cell_offered"]
        expected = min(reference["protected_offered"], reference["oracle_met"] - reference["competitor_met"])
        assert abs(expected / reference["protected_offered"]
                   - case["protective_bound_at_i1_competitor_floor"]) < 1e-9
    pairs = 0
    with announcement.open() as file:
        for row in csv.DictReader(file):
            load, policy = float(row["load"]), row["policy"]
            with_plan = test[load, policy]
            without = test[load, policy.replace("PLAN-MPC-", "PLAN-MPC-no-plan-", 1)]
            for key in ("cell", "protected", "competitor"):
                assert int(row[key + "_with"]) == with_plan[key + "_met"]
                assert int(row[key + "_without"]) == without[key + "_met"]
                assert with_plan[key + "_offered"] == without[key + "_offered"] == int(row[key + "_offered"])
            pairs += 1
    assert pairs == len(headrooms) * 3
    return dict(pairs_checked=pairs, test_floors_checked=len(headrooms))
