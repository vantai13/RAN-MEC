"""Audit saved ladder raw records and project the L_FIX decision panel."""

import argparse
from collections import Counter, defaultdict
import csv
import gzip
import json
from math import isclose
from pathlib import Path
from statistics import mean


ARMS = ("L0", "L1", "L2", "L3", "L4", "REF")
V1_ORACLE = "oracle"
COPY_ORACLE = "copy-based oracle"
TRAIN = tuple(range(18000, 18010))
PILOT = (88100, 88101)


def load(path, window):
    with gzip.open(path, "rt") as source:
        header = json.loads(next(source))
        data = defaultdict(lambda: dict(candidates={}))
        tuned = None
        for line in source:
            row = json.loads(line)
            kind = row["kind"]
            if kind == "tuned":
                tuned = {arm: (arm, tuple(knobs)) for arm, (_, knobs) in row["configurations"].items()}
                continue
            episode = data[row["seed"]]
            if kind in ("episode", "sanity"):
                episode[kind] = row
            if row.get("window_ms") != window:
                continue
            if kind == "candidate":
                key = row["arm"], tuple(row["knobs"])
                assert key not in episode["candidates"]
                episode["candidates"][key] = row
            if kind in (V1_ORACLE, "copy_based_oracle"):
                assert COPY_ORACLE not in episode
                episode[COPY_ORACLE] = row
    return header, data, tuned


def first_hint(episode):
    row = episode["episode"]
    return row["hint"] <= row["anchor"]


def rank(episodes, keys):
    return max(keys, key=lambda key: (
        sum(ep["candidates"][key]["met"] for ep in episodes),
        sum(ep["candidates"][key]["rival_met"] for ep in episodes),
    ))


def knob_label(row):
    return row["arm"] + ":" + "/".join(map(str, row["knobs"]))


def audit(path, window, version):
    header, episodes, tuned = load(path, window)
    assert set(episodes) == set(TRAIN + PILOT)
    for seed, ep in episodes.items():
        assert ep["episode"]["split"] == ("pilot" if seed in PILOT else "train")
        assert (COPY_ORACLE in ep) == (seed in PILOT)
    pilot = [episodes[seed] for seed in PILOT]
    _, train_w200, _ = load(path, 200) if window != 200 else (None, episodes, None)
    trains = [train_w200[seed] for seed in TRAIN]
    options = tuple(pilot[0]["candidates"])
    for ep in episodes.values():
        assert ep["candidates"].keys() == set(options)
    assert {a: rank(trains, [key for key in options if key[0] == a]) for a in ARMS} == tuned
    published = rank(pilot, [tuned[arm] for arm in ARMS[:-1]])
    static = rank(pilot, options)
    train_fixed = rank(trains, options)
    gated = {early: rank(group, options) if group else train_fixed
             for early in (False, True)
             for group in ([ep for ep in trains if first_hint(ep) == early],)}
    region = header["region"]
    config = header["configuration"]
    details = []
    for ep in pilot:
        radio, candidates, oracle = ep["episode"], ep["candidates"], ep[COPY_ORACLE]
        best = candidates[published]
        full = candidates[rank([ep], options)]
        assert len(candidates) == 112
        assert oracle["met"] >= full["met"]
        assert all(row["offered"] == oracle["offered"] for row in candidates.values())
        assert ep["sanity"]["comparisons"] == 224
        assert ep["sanity"]["minimum_margin"] >= 0
        bridge = None
        if not oracle["choice"].startswith(("oracle_menu:", "copy-based oracle menu:")):
            arm, _ = oracle["choice"].split(":")
            winner_key = next(key for key, value in candidates.items()
                              if key[0] == arm and knob_label(value) == oracle["choice"])
            assert candidates[winner_key]["plan"] == oracle["plan"]
            bridge = candidates[arm, (*published[1][:2], *winner_key[1][2:])]
        detail = dict(version=version, cell=header["cell"], region=region, window_ms=window,
                      seed=radio["seed"], offered=oracle["offered"],
                      **{a: candidates[tuned[a]]["met"] for a in ARMS},
                      best=best["met"], oracle=oracle["met"],
                      **{f"gap_{a}": oracle["met"] - candidates[tuned[a]]["met"] for a in ARMS},
                      best_key=knob_label(best), oracle_key=oracle["choice"],
                      best_static=candidates[static]["met"], per_seed=full["met"],
                      train_fixed=candidates[train_fixed]["met"],
                      hint_gate=candidates[gated[first_hint(ep)]]["met"],
                      hint_gate_key=knob_label(candidates[gated[first_hint(ep)]]),
                      hint_first=first_hint(ep), hint_correct=radio["hint_correct"],
                      cross_ms=config["cross"], bridge=bridge["met"] if bridge else None,
                      bridge_key=knob_label(bridge) if bridge else None)
        for side, record in (("best", best), ("oracle", oracle)):
            plan = record["plan"]
            for key in ("ho", "resume", "commit", "end_break"):
                detail[f"{side}_{key}_ms"] = (plan[key] - radio["anchor"]) * .5
            detail[f"{side}_blocking_ms"] = record["blocking_ms"]
            detail[f"{side}_path_bytes"] = record["path_bytes"]
            detail[f"{side}_wrong_mb"] = record["wrong_mb"]
            detail[f"{side}_rlf"] = record["rlf"]
            detail[f"{side}_reason"] = plan["reason"]
            detail[f"{side}_lead_ms"] = (plan["ho"] - radio["hint"]) * .5
        details.append(detail)
    control = {
        (seed, key): tuple(row[field] for field in ("met", "offered", "rival_met", "rival_offered"))
        for seed, ep in episodes.items()
        for key, row in ep["candidates"].items() if key[0] == "L0"
    }
    return details, [ep["episode"] for ep in episodes.values()], control


def write_csv(path, rows):
    with path.open("w", newline="") as out:
        writer = csv.DictWriter(out, fieldnames=tuple(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def aggregate(rows):
    fields = (*ARMS, "best", "oracle", "best_static", "per_seed", "train_fixed", "hint_gate")
    return dict(episodes=len(rows), offered=sum(r["offered"] for r in rows),
                **{field: sum(r[field] for r in rows) for field in fields})


def check_summary(directory, version, details):
    grouped = defaultdict(list)
    for row in details:
        grouped[row["cell"], row["window_ms"]].append(row)
    checked = set()
    for suffix in ("main", "sensitivity"):
        with (directory / f"summary_{suffix}.csv").open(newline="") as source:
            for row in csv.DictReader(source):
                cell, window, arm = row["cell"], int(row["window_ms"]), row["arm"]
                if version == "v1" and arm == "L5" and row["status"] == "NOT_RUN":
                    continue
                key = (cell, window, arm)
                assert key not in checked
                checked.add(key)
                totals = aggregate(grouped[cell, window])
                metric = {"best_published_on_pilot": "best", COPY_ORACLE: "oracle",
                          V1_ORACLE: "oracle"}.get(arm, arm)
                for column, expected in (("met", totals[metric]), ("offered", totals["offered"]),
                                         ("episodes", totals["episodes"])):
                    assert int(row[column]) == expected, (version, key, column, row[column], expected)
                gap = (totals["oracle"] - totals[metric]) / totals["episodes"]
                assert isclose(float(row["oracle_gap_frames"]), gap), (version, key, gap)
    assert len(checked) == len(grouped) * (len(ARMS) + 2)
    print(f"SUMMARY_CHECK {version} rows={len(checked)}")


def main():
    from runs.ladder import design

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--v1", type=Path, required=True)
    parser.add_argument("--v2", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    aggregate_rows = []
    timed = defaultdict(lambda: defaultdict(list))
    radio = {}
    no_migration = {}
    radio_equal = radio_total = control_equal = control_total = 0
    for version, directory in (("v1", args.v1), ("v2", args.v2)):
        details = []
        for path in sorted((directory / "raw").glob("*.jsonl.gz")):
            w200, seeds, l0_w200 = audit(path, 200, version)
            w100, _, l0_w100 = audit(path, 100, version)
            cell = w200[0]["cell"]
            controls = (l0_w200, l0_w100)
            if version == "v1":
                no_migration[cell] = controls
            else:
                for earlier, current in zip(no_migration.pop(cell), controls, strict=True):
                    assert earlier.keys() == current.keys()
                    control_total += len(current)
                    control_equal += sum(earlier[key] == metric for key, metric in current.items())
            details.extend((*w200, *w100))
            for seed in seeds:
                key = (cell, seed["seed"])
                signature = tuple(seed[k] for k in ("anchor", "reference_ho", "hint", "hint_correct",
                                                    "attainable"))
                if version == "v1":
                    radio[key] = (signature, seed["radio_sha256"])
                else:
                    old_signature, old_hash = radio.pop(key)
                    assert old_signature == signature, key
                    radio_total += 1
                    radio_equal += old_hash == seed["radio_sha256"]
            if version == "v2":
                for seed in seeds:
                    record = {"cell": w200[0]["cell"], "region": w200[0]["region"], **seed}
                    timed[record["region"]][record["split"]].append(record)
        assert len(details) == 28
        check_summary(directory, version, details)
        write_csv(args.output / f"episodes_{version}.csv", details)
        for window in (100, 200):
            groups = defaultdict(list)
            for row in details:
                if row["window_ms"] == window:
                    groups[row["region"]].append(row)
                    if row["cell"].startswith("main_"):
                        groups["v1_main_cells"].append(row)
                    if row["cell"].startswith("main_carmap"):
                        groups["matched_carmap_cells"].append(row)
                    groups["all_7_cells"].append(row)
            aggregate_rows.extend(dict(version=version, window_ms=window, scope=group,
                                       **aggregate(group_rows))
                                  for group, group_rows in groups.items())
    write_csv(args.output / "aggregate.csv", aggregate_rows)
    projection = []
    regions = Counter(cell.region for cell in design())
    for region, cells in sorted(regions.items()):
        train = [row["cpu_s"] for row in timed[region]["train"]]
        pilot = [row["cpu_s"] for row in timed[region]["pilot"]]
        cpu_s = cells * (10 * mean(train) + 20 * mean(pilot))
        projection.append(dict(region=region, cells=cells, train_n=len(train), pilot_n=len(pilot),
                               train_mean=mean(train), pilot_mean=mean(pilot),
                               train_max=max(train), pilot_max=max(pilot), cpu_s=cpu_s,
                               wall_h_12=cpu_s / (12 * .9 * 3600),
                               wall_h_32=cpu_s / (32 * .9 * 3600)))
    write_csv(args.output / "decision_projection.csv", projection)
    timing = [row for samples in timed.values() for split in samples.values() for row in split]
    write_csv(args.output / "episodes_timing.csv", timing)
    assert not radio and not no_migration
    print(f"RADIO_CHECK metadata={radio_total}/{radio_total} raw_hash={radio_equal}/{radio_total} "
          f"no_migration_score={control_equal}/{control_total}")
    print("AUDIT_EXIT pilot_comparisons_per_version=3136")


if __name__ == "__main__":
    main()
