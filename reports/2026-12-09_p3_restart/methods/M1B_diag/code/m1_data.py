"""Read ladder raw and expose only common, decision-time information to M1."""
import argparse
from collections import defaultdict
import csv
from dataclasses import dataclass, field
import gzip
import json
from pathlib import Path

import numpy as np

from p3m.ladder import MAIN_OPTIONS, OPTIONS, PUBLISHED
from p3m.mobility import SLOT_MS
from runs.ladder import label

TRAIN = tuple(range(18000, 18010))
PILOT = (88100, 88101)
EXPLORE = tuple(range(58000, 58020))
BRANCHES = ("correct", "wrong")
WINDOWS = (100, 200)
W200 = WINDOWS.index(200)
ARM = tuple(arm for arm, _ in MAIN_OPTIONS)
RADIO = tuple(knobs[:2] for _, knobs in MAIN_OPTIONS)
LABEL = tuple(label(key) for key in MAIN_OPTIONS)
INDEX = {key: i for i, key in enumerate(MAIN_OPTIONS)}
PUB = tuple(i for i, arm in enumerate(ARM) if arm in PUBLISHED)
COPY = tuple(range(len(OPTIONS)))
ELIGIBLE = tuple(i for i, (arm, knobs) in enumerate(MAIN_OPTIONS)
                 if arm != "REF" or knobs[-1] == "ready")
PAIRS = tuple(dict.fromkeys(RADIO))
MENU = {r: np.array([i for i in ELIGIBLE if RADIO[i] == r]) for r in PAIRS}
REFERENCE = {r: INDEX["L0", r] for r in PAIRS}
ORACLE = ("O_copy", "O")
ORACLE_KIND = dict(zip(("copy_based_oracle", "extended_oracle"), ORACLE, strict=True))
INT_FIELDS = ("met", "rival_met", "offered")
COST_FIELDS = ("blocking_ms", "inter_edge_mb", "service_freeze_ms")
TIMELINE = ("ho", "resume", "rlf", "target_out", "target_back")
HINT_FIELDS = ("serving_rsrp_dbm", "target_rsrp_dbm", "serving_sinr_db", "target_sinr_db",
               "a3_margin_db", "time_since_a3_entry_ms", "hint_lead_ms", "link_queue_bytes")
FEATURES = (*HINT_FIELDS, "target_minus_serving_sinr_db", "a3_active", "at_handover", "rlf_at_handover")
# Normalizers for cell descriptors stay fixed even with only one source region.
# Units/scales come from the ladder grid or the StateMigration definition.
DESCRIPTORS = (
    ("size", 5.4), ("dynamic", 1), ("dirty_mb_s", 270), ("speed", 60),
    ("bw", 10), ("cross", 20), ("overhead", 5), ("rivals", 4), ("fps", 90),
    ("budget", 20), ("interruption", 50), ("lead", 100), ("load", 1),
    ("accuracy", 1), ("qout", 6), ("t310", 100), ("reestablish", 100),
)
CATEGORIES = ("profile", "env", "trace_class", "los")


def decision(observation, reference_plan):
    """Use the L0 clock. A3 samples from a different timestamp are inadmissible."""
    sample = observation["hint"]
    at_handover = reference_plan["hint_slot"] is None
    decision_slot = reference_plan["ho"] if at_handover else reference_plan["hint_slot"]
    if at_handover:
        if sample is not None:
            raise ValueError("Nonexistent L0 hint has a recorded sample")
        sample = observation.get("handover")
        a3 = observation.get("a3_entry")
        if sample is None and a3 is not None and a3["slot"] == decision_slot:
            sample = a3
    elif sample is None:
        raise ValueError("Missing sample for an emitted L0 hint")
    if sample is None:
        sample = {}
    elif sample["slot"] != decision_slot:
        raise ValueError("Observation timestamp differs from decision")
    value = {name: sample.get(name) for name in HINT_FIELDS}
    if at_handover:
        value["hint_lead_ms"] = None
    if decision_slot < 0 and not observation.get("causal_pre_crop", False):
        # Legacy pre-crop radio snapshots interpolate toward a subsequent tick.
        for name in HINT_FIELDS[:4]:
            value[name] = None
    value["target_minus_serving_sinr_db"] = (
        value["target_sinr_db"] - value["serving_sinr_db"]
        if value["target_sinr_db"] is not None and value["serving_sinr_db"] is not None else None
    )
    value["a3_active"] = (float(value["time_since_a3_entry_ms"] is not None) if sample else None)
    value["at_handover"] = float(at_handover)
    value["rlf_at_handover"] = (float(reference_plan["reason"].startswith("rf_recovery"))
                               if at_handover else None)
    return decision_slot, value


@dataclass
class Episode:
    seed: int
    split: str
    points: np.ndarray
    costs: np.ndarray
    oracle: dict
    features: dict
    decision_slots: dict
    # Retrospective audit only. Selector APIs receive features and completed train labels.
    realized_lead: dict
    rlf: dict


@dataclass
class Cell:
    name: str
    region: str
    configuration: dict
    episodes: dict = field(default_factory=dict)

    @property
    def accuracy(self):
        return round(1000 * self.configuration["accuracy"])

    @property
    def weights(self):
        return self.accuracy, 1000 - self.accuracy

    def distance(self, other):
        def value(cell, name):
            c = cell.configuration
            return c["size"] * c["dynamic"] * 50 if name == "dirty_mb_s" else c[name]

        numeric = sum(((value(self, name) - value(other, name)) / scale) ** 2
                      for name, scale in DESCRIPTORS)
        categorical = sum(self.configuration[name] != other.configuration[name] for name in CATEGORIES)
        return (numeric + categorical) ** .5


def protected_and_rival(cell, ep, window=W200):
    """Integer thousandths of a frame for exact Fig. 9 ranking."""
    return (ep.points[window, 0, :, :2] * cell.accuracy
            + ep.points[window, 1, :, :2] * (1000 - cell.accuracy))


def check_timeline(plans, seed):
    for r in REFERENCE.values():
        if any(plans[0, r][f] != plans[1, r][f] for f in (*TIMELINE, "hint_slot")):
            raise ValueError(f"Decision clock depends on branch: seed {seed} {RADIO[r]}")
    for index in ELIGIBLE:
        pair = RADIO[index]
        r = REFERENCE[pair]
        for branch in range(2):
            plan = plans[branch, index]
            anchor = plans[branch, r]
            if any(plan[f] != anchor[f] for f in TIMELINE):
                raise ValueError(f"Fixed radio violated: seed {seed} {LABEL[index]} branch {branch}")
            first_decision = anchor["ho"] if anchor["hint_slot"] is None else anchor["hint_slot"]
            starts = [plan["copy_start"], plan["commit"]]
            starts.extend(transfer[0] for kind in ("state_transfers", "input_transfers")
                          for transfer in plan[kind])
            if plan["early_freeze"] is not None:
                starts.append(plan["early_freeze"][0])
            if min(starts) < first_decision:
                raise ValueError(f"Plan starts before decision: seed {seed} {LABEL[index]}")


def build_episode(seed, rows, summary):
    shape = (len(WINDOWS), len(BRANCHES), len(MAIN_OPTIONS), 3)
    points = np.full(shape, -1, dtype=np.int32)
    costs = np.full(shape, np.nan)
    plans = {}
    oracle = defaultdict(dict)
    for row in rows:
        w = WINDOWS.index(row["window_ms"])
        b = BRANCHES.index(row["branch"])
        if row["kind"] in ORACLE_KIND:
            key = ORACLE_KIND[row["kind"]]
            if (w, b) in oracle[key]:
                raise ValueError(f"Duplicate oracle row for seed {seed}")
            oracle[key][w, b] = row
            continue
        i = INDEX[row["arm"], tuple(row["knobs"])]
        if points[w, b, i, 0] >= 0:
            raise ValueError(f"Duplicate candidate row for seed {seed}: {LABEL[i]}")
        points[w, b, i] = [row[n] for n in INT_FIELDS]
        costs[w, b, i] = [np.nan if row[n] is None else row[n] for n in COST_FIELDS]
        if w == W200:
            plans[b, i] = row["plan"]
    if np.any(points < 0):
        raise ValueError(f"Incomplete candidate grid for seed {seed}")
    if np.any(points[..., 0] > points[..., 2]) or np.any(points[..., 2] != points[:, :1, :1, 2]):
        raise ValueError(f"Invalid or inconsistent protected cohort for seed {seed}")
    check_timeline(plans, seed)
    if summary["split"] == "pilot" and set(oracle) != set(ORACLE):
        raise ValueError(f"Missing pilot oracle for seed {seed}")
    for key, results in oracle.items():
        if len(results) != 4:
            raise ValueError(f"Incomplete {key} grid for seed {seed}")
        menu = COPY if key == "O_copy" else range(len(MAIN_OPTIONS))
        for (w, b), row in results.items():
            hi = row["oracle_upper_bound"]
            if row["oracle_exact"] != (hi == row["met"]):
                raise ValueError(f"Invalid {key} exact flag on seed {seed}")
            if (hi < row["met"] or hi > row["offered"] or row["offered"] != points[w, b, 0, 2]
                    or row["met"] < points[w, b, menu, 0].max()):
                raise ValueError(f"{key} under its action set or inconsistent on seed {seed}")
    features, slots, realized, rlf = {}, {}, {}, {}
    for r, ref in REFERENCE.items():
        obs = summary["observations"].get(LABEL[ref])
        if obs is None:
            obs = summary["observations"][f"{r[0]}/{r[1]}"]
        slots[r], features[r] = decision(obs, plans[0, ref])
        hint = plans[0, ref]["hint_slot"]
        realized[r] = None if hint is None else (plans[0, ref]["ho"] - hint) * SLOT_MS
        rlf[r] = plans[0, ref]["reason"].startswith("rf_recovery")
    return Episode(seed, summary["split"], points, costs, dict(oracle), features, slots, realized, rlf)


def cell_names(spec):
    if not spec:
        return None
    names = set()
    for item in spec:
        p = Path(item)
        if p.is_file():
            lines = p.read_text().splitlines()
            if lines and lines[0].split(",")[0] == "cell":
                names.update(row["cell"] for row in csv.DictReader(lines))
            else:
                names.update(line.strip() for line in lines if line.strip() and not line.startswith("#"))
        else:
            names.update(part for part in item.split(",") if part)
    return names


def paths(raw_dirs, names):
    for path in raw_dirs:
        if path.is_file():
            files = [path]
        else:
            root = path / "raw" if (path / "raw").is_dir() else path
            files = sorted(set(root.glob("*.jsonl")) | set(root.glob("*.jsonl.gz")))
        for raw in files:
            stem = raw.name.removesuffix(".gz").removesuffix(".jsonl")
            as_batch = stem.rsplit("_", 2)
            batch_cell = as_batch[0] if len(as_batch) == 3 and all(s.isdecimal() for s in as_batch[1:]) else stem
            if path.is_file() or names is None or stem in names or batch_cell in names:
                yield raw


def load(raw_dirs, names, requested=None, future=False):
    """Use explicit data directories, never search parent directories for data."""
    accepted = {**dict.fromkeys(TRAIN, "train"), **dict.fromkeys(PILOT, "pilot"),
                **dict.fromkeys(EXPLORE, "explore")}
    if future:
        accepted.update({seed: "confirmation" for seed in requested if seed not in accepted})
    cells = {}
    for path in paths(raw_dirs, names):
        open_text = gzip.open if path.suffix == ".gz" else open
        with open_text(path, "rt") as source:
            meta = json.loads(next(source))
            if meta["kind"] != "cell":
                raise ValueError(f"Expected cell header in {path}")
            name = meta["cell"]
            if names is not None and name not in names:
                continue
            cell = cells.setdefault(name, Cell(name, meta["region"], meta["configuration"]))
            if cell.configuration != meta["configuration"] or cell.region != meta["region"]:
                raise ValueError(f"Inconsistent cell metadata in {path}")
            rows, summaries = defaultdict(list), {}
            for line in source:
                row = json.loads(line)
                kind = row["kind"]
                if kind in ("cell", "tuned"):
                    continue
                seed = row["seed"]
                if seed not in accepted or (row["split"] != accepted[seed] and not (
                        future and accepted[seed] == "confirmation")):
                    raise ValueError(f"Seed/split outside this run's allowlist in {path}")
                if requested is not None and seed not in requested and seed not in TRAIN:
                    continue
                if kind == "episode":
                    if seed in summaries:
                        raise ValueError(f"Duplicate seed {seed} in {path}")
                    if accepted[seed] == "confirmation":
                        row["split"] = "confirmation"
                    summaries[seed] = row
                elif kind in ORACLE_KIND or (kind == "candidate"
                                              and (row["arm"], tuple(row["knobs"])) in INDEX):
                    rows[seed].append(row)
            if set(rows) != set(summaries) or set(rows) & set(cell.episodes):
                raise ValueError(f"Duplicate or incomplete episodes in {path}")
            for seed in sorted(rows):
                cell.episodes[seed] = build_episode(seed, rows.pop(seed), summaries[seed])
    if not cells or (names is not None and cells.keys() != names):
        raise ValueError(f"Missing raw cells: {sorted(names - cells.keys()) if names else raw_dirs}")
    for name, cell in cells.items():
        if not set(TRAIN) <= cell.episodes.keys():
            raise ValueError(f"Missing train seeds for {name}")
        if requested is not None and not set(requested) <= cell.episodes.keys():
            raise ValueError(f"Missing requested evaluation seeds for {name}")
    return dict(sorted(cells.items()))


def add_data_arguments(parser: argparse.ArgumentParser):
    parser.add_argument("--raw-dir", nargs="+", type=Path, required=True,
                        help="one or more raw directories or individual raw files")
    parser.add_argument("--cells", nargs="+", help="cell IDs, a newline list, or a manifest CSV")
