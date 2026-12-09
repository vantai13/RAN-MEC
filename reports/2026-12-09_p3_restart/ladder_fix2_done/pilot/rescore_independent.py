"""Independent pilot audit for L_LADDER, 09/12/2026, by a Codex review agent."""

import csv
from fractions import Fraction
import gzip
from itertools import product
import json
from math import isclose
from pathlib import Path
import re
from statistics import mean


ROOT = Path(__file__).resolve().parent / "replay"
WINDOWS = (100, 200)
TRAIN = tuple(range(18000, 18010))
PILOT = (88100, 88101)
RADIO = ((3, 0), (3, 40), (4, 40), (5, 64), (3, 80), (3, 160), (3, 256), (3, 320))
EXTRAS = {
    "L0": ((),),
    "L1": ((),),
    "L2": ((1,), (2,), (3,)),
    "L3": ((50,), (100,), (200,)),
    "L4": ((),),
    "REF": ((0, "ready"), (80, "ready"), (160, "ready"), (320, "ready"), (80, "first")),
}


def label(arm, knobs):
    return arm + ":" + "/".join(map(str, knobs))


GRIDS = {
    arm: [label(arm, radio + extra) for radio, extra in product(RADIO, extras)]
    for arm, extras in EXTRAS.items()
}
ORDER = {choice: i for i, choice in enumerate(choice for grid in GRIDS.values() for choice in grid)}


def read_csv(name):
    with (ROOT / f"{name}.csv").open(newline="") as handle:
        return list(csv.DictReader(handle))


def index(rows, *fields):
    indexed = {}
    for row in rows:
        key = tuple(row[field] for field in fields)
        assert key not in indexed, key
        indexed[key] = row
    return indexed


def rival_loss(row):
    return Fraction(100 * (row["rival_reference_met"] - row["rival_met"]), row["rival_offered"])


def select(choices, episodes, normalize=False):
    def rank(choice):
        rows = [episode[choice] for episode in episodes]
        losses = (sum(map(rival_loss, rows)) if normalize else
                  sum(row["rival_reference_met"] - row["rival_met"] for row in rows))
        return (-sum(row["met"] for row in rows), losses, ORDER[choice])

    return min(choices, key=rank)


def check_row(row):
    plan = row["plan"]
    assert 0 <= row["met"] <= row["offered"]
    assert 0 <= row["rival_met"] <= row["rival_offered"]
    assert plan["ho"] <= plan["resume"]
    assert plan["copy_start"] <= plan["commit"] <= plan["end_break"]
    assert row["rlf"] == plan["rlf"]
    assert row["state_mb"] == plan["copied_mb"] >= row["wrong_mb"] == plan["wrong_mb"] >= 0
    assert min(row["path_bytes"], row["fifo_bytes"]) >= 0
    assert isclose(row["inter_edge_mb"], row["state_mb"] + (row["path_bytes"] + row["fifo_bytes"]) / 1e6)
    assert row["service_freeze_ms"] == (plan["end_break"] - plan["commit"]) / 2
    unmigrated = row["blocking_ms"] is None
    if unmigrated:
        assert (row["arm"] == "L0" or row.get("choice", "").startswith("L0:"))
        assert row["state_mb"] == row["service_freeze_ms"] == 0
    else:
        assert row["blocking_ms"] == max(0, plan["end_break"] - plan["ho"]) / 2


def summary(picks, rows, oracles):
    met = sum(row["met"] for row in rows)
    offered = sum(row["offered"] for row in rows)
    blocking = [row["blocking_ms"] for row in rows if row["blocking_ms"] is not None]
    metrics = {
        "status": "OK", "choices": " ".join(dict.fromkeys(picks)), "episodes": len(rows),
        "offered": offered, "met": met, "met_per_handover": met / len(rows),
        "miss_share": (offered - met) / offered, "blocking_ms": mean(blocking) if blocking else "",
        "oracle_gap_frames": (sum(oracle["met"] for oracle in oracles) - met) / len(rows),
        "rival_loss_pp": mean(map(rival_loss, rows)), "rlf_count": sum(row["rlf"] for row in rows),
    }
    for field in ("service_freeze_ms", "inter_edge_mb", "state_mb", "wrong_mb"):
        metrics[field] = mean(row[field] for row in rows)
    for field in ("rival_reference_met", "rival_met", "rival_offered"):
        metrics[field] = sum(row[field] for row in rows)
    return metrics


def compare(expected, observed):
    assert observed.keys() == expected.keys(), (observed.keys(), expected.keys())
    for field, wanted in expected.items():
        value = observed[field]
        if isinstance(wanted, str):
            equal = value == wanted
        elif isinstance(wanted, int):
            equal = int(value) == wanted
        else:
            equal = isclose(float(value), wanted, rel_tol=1e-12, abs_tol=1e-12)
        assert equal, (observed["cell"], observed["window_ms"], observed["arm"], field, value, wanted)


def audit_cell(path, grid, timing, summaries, headroom):
    with gzip.open(path, "rt") as handle:
        grouped = {kind: [] for kind in ("candidate", "oracle", "sanity", "episode", "cell", "tuned")}
        for line in handle:
            row = json.loads(line)
            grouped[row["kind"]].append(row)

    cell, = grouped["cell"]
    cell_id = cell["cell"]
    assert path.name == cell_id + ".jsonl.gz"
    uses = {"train": TRAIN, "pilot": PILOT}
    expected_episodes = set((split, seed) for split, seeds in uses.items() for seed in seeds)
    episodes = index(grouped["episode"], "split", "seed")
    assert set(episodes) == expected_episodes
    assert all(re.fullmatch(r"[0-9a-f]{64}", row["radio_sha256"]) for row in episodes.values())
    assert len(set(row["radio_sha256"] for row in episodes.values())) == len(episodes)
    assert grid == {"cell": cell_id, "region": cell["region"],
                    **{field: str(value) for field, value in cell["configuration"].items()}}
    assert timing["panel"] == grid["panel"] and timing["region"] == grid["region"]
    assert int(timing["train"]) == len(TRAIN) and int(timing["evaluated"]) == len(PILOT)
    for field in ("cpu_s", "wall_s"):
        assert float(timing[field]) >= sum(row[field] for row in episodes.values())

    candidate = {(split, seed, window): {} for split, seed in expected_episodes for window in WINDOWS}
    for row in grouped["candidate"]:
        check_row(row)
        rows = candidate[row["split"], row["seed"], row["window_ms"]]
        choice = label(row["arm"], row["knobs"])
        assert choice in ORDER and choice not in rows
        rows[choice] = row
    assert all(rows.keys() == ORDER.keys() for rows in candidate.values())

    practice = [candidate["train", seed, 200] for seed in TRAIN]
    tuned_absolute = {arm: select(grid_choices, practice) for arm, grid_choices in GRIDS.items()}
    tuned = {arm: select(grid_choices, practice, normalize=True) for arm, grid_choices in GRIDS.items()}
    recorded, = grouped["tuned"]
    assert tuned == {arm: label(*key) for arm, key in recorded["configurations"].items()}
    disagreements = []
    for arm in tuned:
        if tuned[arm] != tuned_absolute[arm]:
            disagreements.append(("train_W200", arm, tuned_absolute[arm], tuned[arm]))

    oracles = index(grouped["oracle"], "split", "seed", "window_ms")
    sanity = index(grouped["sanity"], "split", "seed")
    assert set(oracles) == {("pilot", seed, window) for seed, window in product(PILOT, WINDOWS)}
    assert set(sanity) == {("pilot", seed) for seed in PILOT}
    margins = {seed: [] for seed in PILOT}
    for key, rows in candidate.items():
        split, seed, window = key
        anchor = rows["L1:3/0" if split == "train" else tuned["L1"]]
        compared = list(rows.values())
        if key in oracles:
            oracle = oracles[key]
            check_row(oracle)
            compared.append(oracle)
            margins[seed].extend(oracle["met"] - row["met"] for row in rows.values())
            if oracle["choice"] in ORDER:
                option = rows[oracle["choice"]]
                assert all(oracle[field] == value for field, value in option.items()
                           if field not in ("arm", "kind", "knobs"))
            else:
                assert re.fullmatch(r"oracle_menu:\d+/-?\d+", oracle["choice"])
                hold, commit = map(int, oracle["choice"].split(":")[1].split("/"))
                assert hold in range(0, 321, 40) and commit in (-80, -40, 0, 20, 40, 80, 120, 200)
                assert oracle["plan"]["commit"] - oracle["plan"]["ho"] == 2 * commit
                assert oracle["met"] > max(row["met"] for row in rows.values())
        for row in compared:
            assert row["offered"] == anchor["offered"] and row["rival_offered"] == anchor["rival_offered"]
            assert row["rival_reference_met"] == anchor["rival_met"]
        if window == 100:
            longer = candidate[split, seed, 200]
            for choice, row in rows.items():
                other = longer[choice]
                assert row["plan"] == other["plan"]
                for met, offered in (("met", "offered"), ("rival_met", "rival_offered")):
                    assert 0 <= other[met] - row[met] <= other[offered] - row[offered]

    for seed, measured in margins.items():
        record = sanity["pilot", seed]
        assert len(measured) == record["comparisons"] == len(ORDER) * len(WINDOWS)
        assert min(measured) == record["minimum_margin"] >= 0
        assert record["scored"] + record["pruned"] == record["menu"] <= 72

    stats = []
    for window in WINDOWS:
        audit_key = (cell_id, str(window))
        pilot = [candidate["pilot", seed, window] for seed in PILOT]
        oracle_rows = [oracles["pilot", seed, window] for seed in PILOT]
        best = select([choice for arm, choice in tuned.items() if arm != "REF"], pilot, normalize=True)
        static = select(ORDER, pilot, normalize=True)
        per_seed = [select(ORDER, [episode]) for episode in pilot]
        best_absolute = select([choice for arm, choice in tuned_absolute.items() if arm != "REF"], pilot)
        static_absolute = select(ORDER, pilot)
        for arm, absolute, saved in (("best_published_on_pilot", best_absolute, best),
                                     ("best_static_in_hindsight", static_absolute, static)):
            if absolute != saved:
                disagreements.append((f"pilot_W{window}", arm, absolute, saved))
        base = {arm: [choice] * len(PILOT) for arm, choice in tuned.items()}
        base["best_published_on_pilot"] = [best] * len(PILOT)
        steps = {arm: base[arm] for arm in ("best_published_on_pilot", "REF")}
        steps["best_static_in_hindsight"] = [static] * len(PILOT)
        steps["best_per_seed_in_hindsight"] = per_seed
        for rows, selections in ((summaries, base), (headroom, steps)):
            for arm, picks in selections.items():
                outcomes = [episode[choice] for episode, choice in zip(pilot, picks, strict=True)]
                observed = rows.pop((*audit_key, arm))
                compare({"cell": cell_id, "region": grid["region"], "panel": grid["panel"],
                         "split": "pilot", "window_ms": window, "arm": arm,
                         **summary(picks, outcomes, oracle_rows)}, observed)
            observed = rows.pop((*audit_key, "oracle"))
            compare({"cell": cell_id, "region": grid["region"], "panel": grid["panel"],
                     "split": "pilot", "window_ms": window, "arm": "oracle",
                     **summary([row["choice"] for row in oracle_rows], oracle_rows, oracle_rows)}, observed)
        l5 = summaries.pop((*audit_key, "L5"))
        compare(dict.fromkeys(l5, "") | {"cell": cell_id, "region": grid["region"], "panel": grid["panel"],
                "split": "pilot", "window_ms": window, "arm": "L5", "status": "NOT_RUN", "episodes": 0}, l5)
        totals = [sum(episode[pick]["met"] for episode, pick in zip(pilot, picks, strict=True))
                  for picks in steps.values()]
        totals.append(sum(row["met"] for row in oracle_rows))
        offered = sum(row["offered"] for row in oracle_rows)
        stats.append((window, best, offered, *totals))

    scored = sum(record["scored"] for record in sanity.values())
    menu = sum(record["menu"] for record in sanity.values())
    comparisons = sum(map(len, margins.values()))
    print(f"{cell_id} comparisons={comparisons} min_margin={min(map(min, margins.values()))} "
          f"oracle_extra_scored={scored}/{menu}")
    for window, best, offered, *totals in stats:
        print(f"  W{window} offered={offered} best={best} "
              f"met_best_REF_static_per_seed_oracle={','.join(map(str, totals))}")
    for split, arm, absolute, saved in disagreements:
        print(f"  RANK_DIFF {split} {arm} absolute={absolute} saved_normalized={saved}")
    return (len(grouped["candidate"]), comparisons, scored, menu, len(disagreements), stats,
            sum(episodes["pilot", seed]["hint_correct"] for seed in PILOT),
            sum(episodes["pilot", seed]["attainable"] for seed in PILOT))


def main():
    grids = index(read_csv("grid"), "cell")
    timing = index(read_csv("timing"), "cell")
    summaries = index(read_csv("summary_main") + read_csv("summary_sensitivity"), "cell", "window_ms", "arm")
    headroom = index(read_csv("headroom_main") + read_csv("headroom_sensitivity"), "cell", "window_ms", "arm")
    summary_count, headroom_count = len(summaries), len(headroom)
    files = sorted((ROOT / "raw").glob("*.jsonl.gz"))
    assert {(file.name.removesuffix(".jsonl.gz"),) for file in files} == timing.keys()
    assert timing.keys() <= grids.keys()
    results = [audit_cell(file, grids[key], timing[key], summaries, headroom)
               for file in files if (key := (file.name.removesuffix(".jsonl.gz"),))]
    assert not summaries and not headroom, (summaries.keys(), headroom.keys())
    candidates, comparisons, scored, menu, disagreements = map(sum, zip(*(row[:5] for row in results), strict=True))
    print(f"PASS cells={len(files)}/{len(grids)} raw_candidates={candidates} "
          f"W200_train_configurations={len(files) * len(GRIDS)} summary_rows={summary_count} "
          f"headroom_rows={headroom_count} candidate_comparisons={comparisons} extra_scored={scored}/{menu} "
          f"absolute_vs_normalized_rank_disagreements={disagreements}")
    for panel in ("main", "sensitivity"):
        subset = [row for path, row in zip(files, results, strict=True)
                  if path.name.startswith("main_") == (panel == "main")]
        hints, attainable = (sum(result[column] for result in subset) for column in (6, 7))
        print(f"{panel} hints_correct={hints}/{len(subset)*len(PILOT)} "
              f"load_attainable={attainable}/{len(subset)*len(PILOT)}")
        for i, window in enumerate(WINDOWS):
            totals = list(map(sum, zip(*(row[5][i][2:] for row in subset), strict=True)))
            print(f"  W{window} offered={totals[0]} met_best_REF_static_per_seed_oracle="
                  + ",".join(map(str, totals[1:])))
    if timing.keys() != grids.keys():
        print("PENDING " + ", ".join(cell for cell, in sorted(grids.keys() - timing.keys())))


if __name__ == "__main__":
    main()
