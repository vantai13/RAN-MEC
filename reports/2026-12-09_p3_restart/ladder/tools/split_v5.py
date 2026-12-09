#!/usr/bin/env python3
"""Decompose ladder raw replays without importing the simulator or its scorer.

Codex, 2026-12-09, H_SPLIT adapted to L_FIX4 and L_FIX4B raw. Python 3.10+, standard library only.
"""

import argparse
from collections import defaultdict
import csv
from decimal import Decimal
import gzip
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import NamedTuple

BRANCHES = ("correct", "wrong")
VIEWS = (*BRANCHES, "weighted")
WINDOWS = (100, 200)
PUBLISHED = ("L0", "L1", "L2", "L3", "L4", "L5")
COPY_ARMS = (*PUBLISHED[:-1], "L1-ew", "REF")
RUNNER_ARMS = (*COPY_ARMS, "L5")
REPLAY_ARMS = (*RUNNER_ARMS, "L5-coord")
DEEPFACE_PHASE_ARM = "L5-deepface-phase"
COPY, EXTENDED = "copy_based_oracle", "extended_oracle"
SCALE = 1000
SLOT_MS = Decimal("0.5")
REFERENCE = ("L0", (3, 0))
LEVELS = ("t", "hindsight_t", "s", "e", "b", "o_copy", "copy_upper", "o_extended", "extended_upper", "b_copy_menu")
GAPS = {
    "s_minus_t": ("s", "t"),
    "hindsight_t_minus_t": ("hindsight_t", "t"),
    "s_minus_hindsight_t": ("s", "hindsight_t"),
    "e_minus_s": ("e", "s"),
    "b_minus_e": ("b", "e"),
    "o_minus_b": ("o_copy", "b"),
    "extended_minus_b": ("o_extended", "b"),
    "copy_hold_commit": ("o_copy", "b_copy_menu"),
    "copy_upper_minus_o": ("copy_upper", "o_copy"),
    "extended_upper_minus_o": ("extended_upper", "o_extended"),
}


class Candidate(NamedTuple):
    met: int
    rival_met: int
    offered: int
    hint_slot: int | None


class Oracle(NamedTuple):
    choice: str
    met: int
    offered: int
    upper: int
    exact: bool


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def config(pair):
    return pair[0], tuple(pair[1])


def label(pick):
    return f"{pick[0]}:" + "/".join(map(str, pick[1]))


def counts(value):
    return f"{Decimal(value) / SCALE:.3f}"


def per_ho(value, episodes):
    return f"{Decimal(value) / (SCALE * episodes):.9f}"


def unique_put(mapping, key, value):
    require(key not in mapping, f"duplicate raw entry {key}")
    mapping[key] = value


class Cell:
    def __init__(self, path):
        self.meta = None
        self.saved_tuned = None
        self.anchors = {}
        self.observations = {}
        self.branch_weights = {}
        self.candidates = defaultdict(dict)
        self.oracles = {}
        self.expected = {}
        opener = gzip.open if path.suffix == ".gz" else open
        with opener(path, "rt", encoding="utf-8") as stream:
            for line in stream:
                self.read(json.loads(line))

        require(self.meta is not None and self.saved_tuned is not None, "missing cell/tuned metadata")
        self.id = self.meta["cell"]
        self.region = self.meta["region"]
        self.settings = self.meta["configuration"]
        self.partition = "main" if self.region == "sourced_profiles" else "sensitivity"
        self.train = tuple(seed for split, seed in self.anchors if split == "train")
        self.splits = tuple(sorted({split for split, _ in self.anchors} - {"train"}))
        require(self.train and self.splits, "missing train or evaluated episodes")
        self.seeds = {split: tuple(seed for s, seed in self.anchors if s == split)
                      for split in self.splits}
        weight = Decimal(str(self.settings["accuracy"])) * SCALE
        require(weight == int(weight) and 0 < weight < SCALE, "invalid three-decimal branch weight")
        self.weights = dict(zip(BRANCHES, (int(weight), SCALE - int(weight))))
        self.order = tuple(self.candidates["train", self.train[0], 200, "correct"])
        self.priority = {pick: -i for i, pick in enumerate(self.order)}
        schema = self.meta.get("schema")
        require(schema in (5, 6), f"unsupported raw schema {schema}")
        replay_arms = REPLAY_ARMS if schema == 5 else (*REPLAY_ARMS, DEEPFACE_PHASE_ARM)
        self.by_arm = {arm: tuple(pick for pick in self.order if pick[0] == arm)
                       for arm in replay_arms}
        require(len(self.order) == 24 * len(replay_arms)
                and all(len(menu) == 24 for menu in self.by_arm.values()),
                f"expected {len(replay_arms)} replay arms with 24 configurations each")
        self.menus = {
            "published": tuple(pick for pick in self.order if pick[0] in PUBLISHED),
            "runner": tuple(pick for pick in self.order if pick[0] in RUNNER_ARMS),
        }
        self.copy_menu = tuple(pick for pick in self.order if pick[0] in COPY_ARMS)
        self.validate()

    def read(self, row):
        kind = row["kind"]
        if kind == "cell":
            require(self.meta is None, "duplicate cell metadata")
            self.meta = row
        elif kind == "tuned":
            require(self.saved_tuned is None, "duplicate tuned metadata")
            self.saved_tuned = {arm: config(pick) for arm, pick in row["configurations"].items()}
        elif kind == "episode":
            key = row["split"], row["seed"]
            unique_put(self.anchors, key, row["anchor"])
            unique_put(self.observations, key, row["observations"])
        elif kind == "branch":
            key = row["split"], row["seed"], row["branch"]
            unique_put(self.branch_weights, key, Decimal(str(row["weight"])) * SCALE)
        elif kind in ("candidate", COPY, EXTENDED):
            key = row["split"], row["seed"], row["window_ms"], row["branch"]
            if kind == "candidate":
                pick = config((row["arm"], row["knobs"]))
                unique_put(self.candidates[key], pick, Candidate(row["met"], row["rival_met"],
                                                                 row["offered"], row["hint_slot"]))
            else:
                oracle = Oracle(row["choice"], row["met"], row["offered"],
                                row["oracle_upper_bound"], row["oracle_exact"])
                unique_put(self.oracles, (*key, kind), oracle)

    def validate(self):
        expected = {(split, seed, window, branch) for split, seed in self.anchors
                    for window in WINDOWS for branch in BRANCHES}
        require(set(self.candidates) == expected, "candidate episode coverage differs from metadata")
        require(set(self.branch_weights) == {(s, i, b) for s, i, _, b in expected}, "branch coverage")
        require(set(self.oracles) == {(*key, kind) for key in expected if key[0] != "train"
                                     for kind in (COPY, EXTENDED)}, "oracle episode coverage")
        for key, rows in self.candidates.items():
            split, seed, window, branch = key
            offered = rows[REFERENCE].offered
            require(tuple(rows) == self.order, f"{key} candidate grid or order differs")
            require(self.branch_weights[split, seed, branch] == self.weights[branch],
                    f"{key} inconsistent branch weight")
            require(rows and all(0 <= r.met <= offered == r.offered for r in rows.values()),
                    f"{key} candidate met/offered mismatch")
            require(offered == self.candidates[split, seed, window, "correct"][REFERENCE].offered,
                    f"{key} branch cohorts differ")
            if split == "train":
                continue
            copy, extended = (self.oracles[(*key, kind)] for kind in (COPY, EXTENDED))
            for oracle in (copy, extended):
                require(0 <= oracle.met <= oracle.upper <= offered == oracle.offered
                        and oracle.exact == (oracle.met == oracle.upper), f"{key} oracle certificate")
            best_l5 = max(rows[pick].met for pick in self.by_arm["L5"])
            require(copy.met >= max(rows[pick].met for pick in self.copy_menu)
                    and extended.met == max(copy.met, best_l5)
                    and extended.upper == max(copy.upper, best_l5), f"{key} oracle menu mismatch")

    def expected_scores(self, split, seed, window):
        key = split, seed, window
        if key not in self.expected:
            good, bad = (self.candidates[(*key, branch)] for branch in BRANCHES)
            p, q = (self.weights[b] for b in BRANCHES)
            self.expected[key] = {
                pick: (p * good[pick].met + q * bad[pick].met,
                       p * good[pick].rival_met + q * bad[pick].rival_met)
                for pick in self.order
            }
        return self.expected[key]

    def rank(self, menu, split, seeds, window):
        scores = [self.expected_scores(split, seed, window) for seed in seeds]
        return max(menu, key=lambda pick: (sum(s[pick][0] for s in scores),
                                          sum(s[pick][1] for s in scores), self.priority[pick]))

    def t_gate(self, reference):
        menus = dict(self.by_arm)
        for name, timer in (("REF-A3", False), ("REF-timer", True)):
            menus[name] = tuple(pick for pick in menus["REF"] if (pick[1][-1] == "anchor_timer") == timer)
        menus["L5-fixed-3x"] = tuple(pick for pick in menus["L5"] if pick[1][-1] == 3)
        tuned = {name: self.rank(menu, "train", self.train, 200) for name, menu in menus.items()}
        train_best = self.rank([tuned[arm] for arm in PUBLISHED], "train", self.train, 200)
        tuned["train_selected_best_published"] = train_best
        require(tuned == self.saved_tuned, "T mismatch against raw runner tuned configurations")
        reference_checks = 0
        results = {}
        for split in self.splits:
            for window in WINDOWS:
                seeds = self.seeds[split]
                best = self.rank([tuned[arm] for arm in PUBLISHED], split, seeds, window)
                name = f"hindsight_best_published_on_{split}"
                results[split, window] = train_best, best
                if reference is not None:
                    for branch in VIEWS:
                        for arm, pick in {**tuned, name: best}.items():
                            self.check_summary(reference, split, window, branch, arm,
                                               dict.fromkeys(seeds, pick))
                            reference_checks += 1
                met = sum(self.expected_scores(split, seed, window)[train_best][0] for seed in seeds)
                print(f"T PASS cell={self.id} split={split} W{window} "
                      f"choice={label(train_best)} met={counts(met)} HO={len(seeds)}", flush=True)
        return tuned, results, reference_checks

    def check_summary(self, reference, split, window, view, arm, picks):
        key = self.id, split, window, view, arm
        require(key in reference, f"missing runner reference {key}")
        saved = reference[key]
        branches = BRANCHES if view == "weighted" else (view,)
        rows = [(self.weights[b] if view == "weighted" else SCALE,
                 self.candidates[split, seed, window, b][pick])
                for seed, pick in picks.items() for b in branches]
        met = sum(w * row.met for w, row in rows)
        offered = sum(w * row.offered for w, row in rows)
        choices = " ".join(dict.fromkeys(map(label, picks.values())))
        require(saved["choices"] == choices and int(saved["episodes"]) == len(picks)
                and same_reference_count(met, saved["met"])
                and same_reference_count(offered, saved["offered"]),
                f"runner mismatch {key}: raw {choices} {counts(met)}/{counts(offered)} "
                f"over {len(picks)} HO, runner {saved['choices']} {saved['met']}/{saved['offered']} "
                f"over {saved['episodes']} HO")

    def metadata(self, split, window):
        return dict(cell=self.id, partition=self.partition, region=self.region,
                    panel=self.settings["panel"], profile=self.settings["profile"],
                    split=split, window_ms=window)

    def analyze(self, tuned, trained_best, reference):
        for (split, window), (best, hindsight_best) in trained_best.items():
            seeds = self.seeds[split]
            meta = self.metadata(split, window)
            for arm in PUBLISHED:
                static = self.rank(self.by_arm[arm], split, seeds, window)
                for view in VIEWS:
                    branches = BRANCHES if view == "weighted" else (view,)
                    totals = defaultdict(int)
                    for seed in seeds:
                        for branch in branches:
                            rows = self.candidates[split, seed, window, branch]
                            w = self.weights[branch] if view == "weighted" else SCALE
                            totals["t"] += w * rows[tuned[arm]].met
                            totals["s"] += w * rows[static].met
                            totals["offered"] += w * rows[static].offered
                    yield "static_by_arm", dict(**meta, branch=view, arm=arm, handovers=len(seeds),
                                                t_choice=label(tuned[arm]), s_choice=label(static),
                                                offered=counts(totals["offered"]),
                                                **measure(totals, len(seeds), ("t", "s"), ("s_minus_t",)))
            for menu_name, menu in self.menus.items():
                static = self.rank(menu, split, seeds, window)
                adaptive = {seed: self.rank(menu, split, (seed,), window) for seed in seeds}
                if menu_name == "runner" and reference is not None:
                    for view in VIEWS:
                        self.check_summary(reference, split, window, view, "hindsight_best_static",
                                           dict.fromkeys(seeds, static))
                        self.check_summary(reference, split, window, view, "hindsight_best_per_seed",
                                           adaptive)
                meta_menu = dict(**meta, menu=menu_name)
                for seed, episode_pick in adaptive.items():
                    yield "e_features", self.features(meta_menu, seed, menu, episode_pick)
                    for branch in BRANCHES:
                        key = split, seed, window, branch
                        rows = self.candidates[key]
                        pick_b = max(menu, key=lambda pick: (rows[pick].met, rows[pick].rival_met,
                                                             self.priority[pick]))
                        b_copy = max(rows[pick].met for pick in self.copy_menu)
                        copy, extended = (self.oracles[(*key, kind)] for kind in (COPY, EXTENDED))
                        levels = dict(t=rows[best].met, hindsight_t=rows[hindsight_best].met, s=rows[static].met, e=rows[episode_pick].met,
                                      b=rows[pick_b].met, o_copy=copy.met, copy_upper=copy.upper,
                                      o_extended=extended.met, extended_upper=extended.upper,
                                      b_copy_menu=b_copy)
                        yield "episodes", dict(**meta_menu, seed=seed, branch=branch,
                                               weight=counts(self.weights[branch]),
                                               offered=copy.offered,
                                               **{f"{stage}_met": value for stage, value in levels.items()},
                                               copy_exact=copy.exact, extended_exact=extended.exact,
                                               t_choice=label(best), hindsight_t_choice=label(hindsight_best), s_choice=label(static),
                                               e_choice=label(episode_pick), b_choice=label(pick_b),
                                               o_copy_choice=copy.choice, o_extended_choice=extended.choice)

    def features(self, meta, seed, menu, winner):
        split, window = meta["split"], meta["window_ms"]
        anchor = self.anchors[split, seed]
        scores = self.expected_scores(split, seed, window)
        reference = self.candidates[split, seed, window, "correct"][REFERENCE].hint_slot
        require(reference == self.candidates[split, seed, window, "wrong"][REFERENCE].hint_slot,
                f"seed {seed}: reference hint differs by branch")
        if reference is None:
            order = "unavailable"
        elif reference < anchor:
            order = "hint_first"
        elif anchor < reference:
            order = "anchor_first"
        else:
            order = "simultaneous"
        observation = self.observations[split, seed][label(winner)]
        fields = ("slot", "serving_rsrp_dbm", "target_rsrp_dbm", "serving_sinr_db", "target_sinr_db",
                  "a3_margin_db", "time_since_a3_entry_ms", "hint_lead_ms", "link_queue_bytes")
        features = {f"{event}_{field}": (observation[event] or {}).get(field)
                    for event in ("hint", "a3_entry") for field in fields}
        return dict(**meta, seed=seed, e_choice=label(winner),
                    e_expected_met=counts(scores[winner][0]),
                    tied_on_expected_met=sum(scores[pick][0] == scores[winner][0] for pick in menu),
                    tied_on_expected_met_and_rival=sum(scores[pick] == scores[winner] for pick in menu),
                    reference_choice=label(REFERENCE), configured_hint_lead_ms=self.settings["lead"],
                    hint_anchor_order=order, reference_hint_slot=reference, a3_anchor_slot=anchor,
                    hint_minus_anchor_ms=None if reference is None else (reference - anchor) * SLOT_MS,
                    **features, rlf_forced=observation["rlf_forced"],
                    dirty_mb_s=observation["dirty_mb_s"],
                    state_size_mb=self.settings["size"], speed_kmh=self.settings["speed"],
                    hint_trace_class=self.settings["trace_class"])


def same_reference_count(value, saved):
    # Runner CSV stores binary floats. Compare the integer count in thousandths.
    return abs(Decimal(saved) * SCALE - value) < Decimal("0.00001")


def read_reference(directory):
    paths = [directory / f"{kind}_{group}.csv" for kind in ("summary", "headroom")
             for group in ("main", "sensitivity")]
    reference = {}
    for path in paths:
        if not path.is_file():
            continue
        with path.open(newline="", encoding="utf-8") as stream:
            for row in csv.DictReader(stream):
                key = row["cell"], row["split"], int(row["window_ms"]), row["branch"], row["arm"]
                if key in reference:
                    require(reference[key] == row, f"inconsistent runner rows for {key}")
                reference[key] = row
    return reference or None


def measure(totals, episodes, levels=LEVELS, gaps=GAPS):
    values = {f"{stage}_met": counts(totals[stage]) for stage in levels}
    values.update({f"{stage}_frames_per_ho": per_ho(totals[stage], episodes) for stage in levels})
    for gap in gaps:
        high, low = GAPS[gap]
        delta = totals[high] - totals[low]
        values[f"{gap}_frames"] = counts(delta)
        values[f"{gap}_frames_per_ho"] = per_ho(delta, episodes)
    return values


class Totals:
    def __init__(self):
        self.rows = defaultdict(lambda: defaultdict(int))

    def add(self, row):
        branch, partition = row["branch"], row["partition"]
        groups = [("cell", row["cell"], row["region"], row["panel"], row["profile"]),
                  ("panel", partition, "", "", "")]
        if partition == "sensitivity" and row["profile"].startswith("carmap"):
            groups.append(("panel", "carmap_sensitivity", "", "", "carmap"))
        for view, weight in ((branch, SCALE), ("weighted", int(Decimal(row["weight"]) * SCALE))):
            for scope, name, region, panel, profile in groups:
                key = (scope, name, partition, region, panel, profile, row["split"],
                       row["window_ms"], row["menu"], view)
                totals = self.rows[key]
                totals["handovers"] += int(view != "weighted" or branch == "correct")
                totals["weight"] += weight
                totals["offered"] += weight * row["offered"]
                for stage in LEVELS:
                    totals[stage] += weight * row[f"{stage}_met"]
                totals["copy_unresolved"] += int(not row["copy_exact"])
                totals["extended_unresolved"] += int(not row["extended_exact"])

    def summaries(self):
        fields = ("scope", "group", "partition", "region", "panel", "profile", "split",
                  "window_ms", "menu", "branch")
        for key, values in sorted(self.rows.items()):
            n = values["handovers"]
            require(values["weight"] == SCALE * n, f"{key} incorrect branch denominator")
            if key[-1] == "weighted":
                require(values["t"] <= values["s"] <= values["e"] <= values["b"]
                        <= values["o_extended"] <= values["extended_upper"],
                        f"{key} weighted level ordering")
            yield dict(zip(fields, key), handovers=n, offered=counts(values["offered"]),
                       copy_n_inexact_branches=values["copy_unresolved"],
                       extended_n_inexact_branches=values["extended_unresolved"],
                       **measure(values, n))


def run(args):
    base = args.raw_dir
    require(base.is_dir(), f"raw directory does not exist: {base}")
    paths = sorted(p for p in base.rglob("*") if p.is_file() and
                   (p.name.endswith((".jsonl.gz", ".jsonl")) and ".partial." not in p.name))
    require(paths, f"no raw cell JSONL files in {base}")
    references, seen = {}, set()
    checked, summary_checks = 0, 0
    totals = Totals()
    output = args.output
    if not args.verify_only:
        require(output is not None, "--output is required unless --verify-only is used")
        output.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix=".split-", dir=output or Path.cwd()) as temp:
        with Csvs(Path(temp)) as csvs:
            for path in paths:
                try:
                    directory = args.reference_dir or path.parent.parent
                    if directory not in references:
                        references[directory] = read_reference(directory)
                    reference = references[directory]
                    if args.reference_dir is not None:
                        require(reference is not None, f"no runner reference CSVs in {directory}")
                    cell = Cell(path)
                    for split in cell.splits:
                        unique_put_id = (cell.id, split)
                        require(unique_put_id not in seen, f"duplicate cell/split {unique_put_id}")
                        seen.add(unique_put_id)
                    tuned, best, n_checks = cell.t_gate(reference)
                    checked += len(tuned)
                    summary_checks += n_checks
                    if not args.verify_only:
                        for table, row in cell.analyze(tuned, best, reference):
                            if table == "episodes":
                                totals.add(row)
                            csvs.write(table, row)
                except (KeyError, ValueError) as exc:
                    raise ValueError(f"{path}: {exc}") from exc
            if not args.verify_only:
                for row in totals.summaries():
                    csvs.write("decomposition", row)
        for path in Path(temp).glob("*.csv"):
            path.replace(output / path.name)
    print(f"T_GATE_PASS cells={len(seen)} raw_tuned_checks={checked} runner_summary_checks={summary_checks}")
    if not args.verify_only:
        print(f"SPLIT_PASS output={output} groups={len(totals.rows)}")


class Csvs:
    def __init__(self, directory):
        self.directory = directory
        self.files = {}
        self.writers = {}

    def __enter__(self):
        return self

    def write(self, name, row):
        if name not in self.writers:
            handle = (self.directory / f"{name}.csv").open("w", newline="", encoding="utf-8")
            self.files[name] = handle
            writer = csv.DictWriter(handle, fieldnames=row.keys())
            writer.writeheader()
            self.writers[name] = writer
        self.writers[name].writerow(row)

    def __exit__(self, *exc):
        for handle in self.files.values():
            handle.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raw_dir", type=Path, help="raw directory or parent of raw shards")
    parser.add_argument("--output", "-o", type=Path, help="directory for decomposition CSVs")
    parser.add_argument("--reference-dir", type=Path,
                        help="directory with runner summary/headroom CSVs (default: beside raw)")
    parser.add_argument("--verify-only", action="store_true", help="check T without decomposing")
    args = parser.parse_args()
    try:
        run(args)
    except (OSError, ValueError) as exc:
        parser.exit(1, f"SPLIT_STOP {exc}\n")


if __name__ == "__main__":
    main()
