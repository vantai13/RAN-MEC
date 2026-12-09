"""Verify L5 pilot artifacts from both sets of raw rows, without the scorer."""

import argparse
from collections import Counter, defaultdict
import csv
import gzip
import json
from math import isclose
from pathlib import Path
from statistics import mean


LEGACY = ("L0", "L1", "L2", "L3", "L4", "REF")
ARMS = (*LEGACY, "L5", "L5-coord")
TRAIN = tuple(range(18000, 18010))
PILOT = (88100, 88101)
WINDOWS = (100, 200)


def read_cell(path):
    result = defaultdict(dict)
    with gzip.open(path, "rt") as stream:
        for line in stream:
            row = json.loads(line)
            kind = row["kind"]
            key = {
                "candidate": lambda: (row["seed"], row["window_ms"], row["arm"], tuple(row["knobs"])),
                "oracle": lambda: (row["seed"], row["window_ms"]),
                "copy_oracle": lambda: (row["seed"], row["window_ms"]),
                "episode": lambda: row["seed"],
                "sanity": lambda: row["seed"],
                "cell": lambda: None,
                "tuned": lambda: None,
                "input_sensitivity": lambda: (row["seed"], row["window_ms"],
                                              row["plan"]["resync"]["input_scale"]),
            }[kind]()
            assert key not in result[kind], (path, kind, key)
            result[kind][key] = row
    return result


def legacy_form(row):
    row = dict(row)
    row.pop("early_freeze_ms", None)
    row["plan"] = {k: v for k, v in row["plan"].items() if k not in ("early_freeze", "resync")}
    if row["kind"] == "copy_oracle":
        row.update(kind="oracle", arm="oracle")
    return json.dumps(row, sort_keys=True)


def compare_legacy(new, old, counts, label):
    new, old = map(legacy_form, (new, old))
    if new == old:
        counts[f"{label}_complete_rows_bit_identical"] += 1
    else:
        new, old = map(json.loads, (new, old))
        for left, right, fields in (
            (new, old, ("inter_edge_mb", "state_mb", "wrong_mb")),
            (new["plan"], old["plan"], ("copied_mb", "wrong_mb")),
        ):
            for field in fields:
                a, b = left.pop(field), right.pop(field)
                if json.dumps(a) != json.dumps(b):
                    assert abs(a - b) <= 1e-12, (label, field, a, b)
                    counts[f"{label}_float_fields_differ"] += 1
                    name = f"{label}_max_float_abs_delta_mb"
                    counts[name] = max(counts[name], abs(a - b))
        assert json.dumps(new, sort_keys=True) == json.dumps(old, sort_keys=True), (label, new, old)
    counts[f"{label}_outcome_rows_bit_identical"] += 1


def tune(candidates, arm):
    order = [knobs for seed, window, family, knobs in candidates
             if seed == TRAIN[0] and window == 200 and family == arm]
    if arm.startswith("L5"):
        assert len(order) == 24 and {knobs[-1] for knobs in order} == {1.5, 3, 10}
    counts = {}
    for knobs in order:
        rows = [candidates[seed, 200, arm, knobs] for seed in TRAIN]
        counts[knobs] = sum(row["met"] for row in rows), sum(row["rival_met"] for row in rows)
    # max keeps the earliest grid position on ties.
    return max(counts, key=counts.__getitem__)


def aggregate(rows):
    blocking = [row["blocking_ms"] for row in rows if row["blocking_ms"] is not None]
    return dict(episodes=len(rows), met=sum(row["met"] for row in rows),
                offered=sum(row["offered"] for row in rows),
                met_per_handover=mean(row["met"] for row in rows),
                blocking_ms=mean(blocking) if blocking else None, blocking_episodes=len(blocking),
                early_freeze_ms=mean(row["early_freeze_ms"] for row in rows),
                inter_edge_mb=mean(row["inter_edge_mb"] for row in rows),
                wrong_mb=mean(row["wrong_mb"] for row in rows),
                rival_met=sum(row["rival_met"] for row in rows),
                rival_offered=sum(row["rival_offered"] for row in rows))


def verify(new, old, counts, accumulators):
    assert new["cell"] == old["cell"]
    cell = new["cell"][None]["cell"]
    prefix = "main" if new["cell"][None]["configuration"]["panel"] == "main" else "sensitivity"
    assert set(new["episode"]) == {*TRAIN, *PILOT}
    for seed, episode in new["episode"].items():
        assert episode["split"] == ("train" if seed in TRAIN else "pilot")
        for field in ("anchor", "reference_ho", "hint", "hint_correct", "attainable"):
            assert episode[field] == old["episode"][seed][field], (cell, seed, field)
        counts["saved_v1_radio_hashes_bit_identical"] += (
            episode["radio_sha256"] == old["episode"][seed]["radio_sha256"])
        counts["legacy_episode_events_bit_identical"] += 1
    expected_legacy = {key for key in new["candidate"] if key[2] in LEGACY}
    assert expected_legacy == old["candidate"].keys()
    for key in expected_legacy:
        compare_legacy(new["candidate"][key], old["candidate"][key], counts, "legacy_candidate")
    assert new["copy_oracle"].keys() == old["oracle"].keys()
    for key, row in old["oracle"].items():
        compare_legacy(new["copy_oracle"][key], row, counts, "copy_oracle")

    selected = {arm: tune(new["candidate"], arm) for arm in ARMS}
    for arm, knobs in selected.items():
        assert new["tuned"][None]["configurations"][arm] == [arm, list(knobs)]
        if arm in LEGACY:
            assert new["tuned"][None]["configurations"][arm] == old["tuned"][None]["configurations"][arm]
            counts["legacy_tuning_bit_identical"] += 1
        counts["train_choices_verified"] += 1

    candidates = defaultdict(list)
    for (seed, window, arm, _), rec in new["candidate"].items():
        assert seed in (*TRAIN, *PILOT) and window in WINDOWS and arm in ARMS
        if arm in ("L5", "L5-coord"):
            check_bytes(rec)
        candidates[seed, window].append(rec)
    for key, rows in candidates.items():
        assert len(rows) == 160
        assert len({row["offered"] for row in rows}) == 1
        assert len({row["rival_offered"] for row in rows}) == 1
    assert len(new["candidate"]) == 160 * (len(TRAIN) + len(PILOT)) * len(WINDOWS)

    compare = []
    results = {}
    for window in WINDOWS:
        for seed in PILOT:
            key = seed, window
            oracle, copy_oracle = (new[name][key] for name in ("oracle", "copy_oracle"))
            for row in candidates[key]:
                if row["arm"] == "L5-coord":
                    continue
                assert oracle["met"] >= row["met"], (cell, key, row)
                counts["oracle_vs_main_candidate_comparisons"] += 1
                if row["arm"] == "L5":
                    counts["oracle_vs_l5_candidate_comparisons"] += 1
            assert oracle["met"] >= copy_oracle["met"]
            best_l5 = max(row["met"] for row in candidates[key] if row["arm"] == "L5")
            counts["copy_oracle_below_any_l5"] += best_l5 > copy_oracle["met"]
            if oracle["choice"].startswith("L5:"):
                counts["oracle_choice_l5"] += 1
            chosen = new["candidate"][seed, window, "L5", selected["L5"]]
            compare.append(dict(seed=seed, window_ms=window, cell=cell, l5=chosen["met"],
                                copy_oracle=copy_oracle["met"], oracle=oracle["met"],
                                oracle_choice=oracle["choice"], best_l5=best_l5))

        series = {arm: [new["candidate"][seed, window, arm, selected[arm]] for seed in PILOT]
                  for arm in ARMS}
        series.update({name: [new[name][seed, window] for seed in PILOT]
                       for name in ("copy_oracle", "oracle")})
        for scale in (.5, 2.):
            probes = [new["input_sensitivity"][seed, window, scale] for seed in PILOT]
            for row in probes:
                check_bytes(row)
                assert tuple(row["knobs"]) == selected["L5"]
            series[f"L5-input-{scale:g}x"] = probes
        results[window] = {arm: aggregate(rows) for arm, rows in series.items()}
        for arm, rows in series.items():
            accumulators[prefix, window, arm].extend(rows)
    for row in new["sanity"].values():
        assert row["minimum_margin"] == 0 and row["comparisons"] == 272
    assert set(new["sanity"]) == set(PILOT)

    timings = {}
    for split, seeds in (("train", TRAIN), ("pilot", PILOT)):
        timings[split] = [new["episode"][seed] for seed in seeds]
    phases = Counter()
    for arm in ("L5", "L5-coord"):
        for seed in PILOT:
            row = new["candidate"][seed, 200, arm, selected[arm]]
            event = row["plan"]["resync"]
            status = row["plan"]["reason"].split("|")[-1]
            phases[f"{arm} {status}"] += 1
            phases[f"{arm} checkpoint_before_crop"] += event["source_start"] < 0
            phases[f"{arm} ready_by_ho"] += event["ready_at"] is not None and event["aborted_at"] is None
            phases[f"{arm} complete"] += event["complete"]
    return dict(region=prefix, tuned=selected, metrics=results, timings=timings,
                comparisons=compare, phases=phases)


def check_bytes(row):
    event = row["plan"]["resync"]
    assert event["replayed_items"] <= event["input_items"]
    assert isclose(row["wrong_mb"], event["wrong_archive_mb"] + event["wrong_replay_mb"])
    assert isclose(row["state_mb"], event["archive_mb"] + event["replay_mb"] + row["wrong_mb"])
    assert isclose(row["inter_edge_mb"], row["state_mb"] + (row["path_bytes"] + row["fifo_bytes"]) / 1e6)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("baseline", type=Path)
    parser.add_argument("replay", type=Path)
    args = parser.parse_args()
    counts, accumulators, cells = Counter(), defaultdict(list), {}
    paths = sorted((args.replay / "raw").glob("*.jsonl.gz"))
    assert len(paths) == 7
    for path in paths:
        cells[path.name.removesuffix(".jsonl.gz")] = verify(
            read_cell(path), read_cell(args.baseline / "raw" / path.name), counts, accumulators)
    by_panel = {}
    for (panel, window, arm), rows in accumulators.items():
        by_panel.setdefault(panel, {}).setdefault(window, {})[arm] = aggregate(rows)
    verified = 0
    for panel in ("main", "sensitivity"):
        with (args.replay / f"summary_{panel}.csv").open() as stream:
            for row in csv.DictReader(stream):
                if row["arm"].startswith("best_"):
                    continue
                expected = cells[row["cell"]]["metrics"][int(row["window_ms"])][row["arm"]]
                for name, value in expected.items():
                    if name != "blocking_episodes":
                        assert (not row[name]) if value is None else isclose(float(row[name]), value), (
                            panel, row["cell"], row["arm"], name, row[name], value)
                verified += 1
    counts["summary_rows_independently_verified"] = verified
    phases = Counter()
    for result in cells.values():
        phases.update(result["phases"])
    timing = {}
    for split in ("train", "pilot"):
        episodes = [row for result in cells.values() for row in result["timings"][split]]
        timing[split] = dict(
            episodes=len(episodes),
            **{field: dict(mean=mean(row[field] for row in episodes),
                           maximum=max(row[field] for row in episodes),
                           total=sum(row[field] for row in episodes))
               for field in episodes[0] if "_cpu_s" in field or "_slot_evaluations" in field},
        )
    print(json.dumps(dict(checks=counts, by_panel=by_panel, cells=cells, timings=timing,
                          phases=phases), indent=2))


if __name__ == "__main__":
    main()
