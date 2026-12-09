"""Đếm lại pilot V_LADDER từ JSONL gzip bằng thư viện chuẩn, ngày 09/12/2026."""

import argparse
from collections import Counter, defaultdict
import gzip
from itertools import product
import json
from math import isclose
from pathlib import Path
from statistics import mean


RAW = Path(__file__).resolve().parent.parent / "ladder_v1_pilot/pilot/replay/raw"
RADIO = ((3, 0), (3, 40), (4, 40), (5, 64), (3, 80), (3, 160), (3, 256), (3, 320))
EXTRAS = {
    "L0": ((),), "L1": ((),), "L2": ((1,), (2,), (3,)),
    "L3": ((50,), (100,), (200,)), "L4": ((),),
    "REF": ((0, "ready"), (80, "ready"), (160, "ready"), (320, "ready"), (80, "first")),
}
GRID = {arm: [(arm, radio + extra) for radio, extra in product(RADIO, extras)]
        for arm, extras in EXTRAS.items()}
ORDER = {key: i for i, key in enumerate(key for grid in GRID.values() for key in grid)}
PUBLISHED = ("L0", "L1", "L2", "L3", "L4")
WINDOWS = (100, 200)
TRAIN = tuple(range(18000, 18010))
PILOT = (88100, 88101)
EXPECTED = dict(zip((*GRID, "best_published", "oracle"), (346, 458, 472, 469, 508, 475, 510, 528)))
MAIN_PROFILES = {
    "carmap23": (2.3, .041), "carmap43": (4.3, .471), "carmap54": (5.4, .573),
    "emp046": (.46, 1.), "sim20": (3., .2), "sim60": (3., .6), "sim100": (3., 1.),
}


def require(condition, context):
    if not condition:
        raise ValueError(context)


def insert(mapping, key, value):
    require(key not in mapping, ("trùng khóa raw", key))
    mapping[key] = value


def read_raw(path):
    groups = defaultdict(dict)
    with gzip.open(path, "rt", encoding="utf-8") as handle:
        for line in handle:
            row = json.loads(line)
            kind = row["kind"]
            if kind == "candidate":
                key = row["arm"], tuple(row["knobs"])
                insert(groups[kind].setdefault((row["split"], row["seed"], row["window_ms"]), {}), key, row)
            elif kind == "oracle":
                insert(groups[kind], (row["split"], row["seed"], row["window_ms"]), row)
            elif kind in ("episode", "sanity"):
                insert(groups[kind], (row["split"], row["seed"]), row)
            elif kind in ("cell", "tuned"):
                insert(groups, kind, row)
            else:
                raise ValueError((path, kind))
    return groups


def select(choices, episodes):
    def rank(key):
        met = sum(scores[key]["met"] for scores in episodes)
        lost = sum(scores[key]["rival_reference_met"] - scores[key]["rival_met"] for scores in episodes)
        return -met, lost, ORDER[key]

    return min(choices, key=rank)


def check_row(row, reference):
    plan = row["plan"]
    require(row["offered"] == reference["offered"] > 0, "cohort protected đổi")
    require(row["rival_offered"] == reference["rival_offered"] > 0, "cohort rival đổi")
    require(row["rival_reference_met"] == reference["rival_met"], "mốc rival sai")
    for field in ("", "rival_"):
        require(0 <= row[field + "met"] <= row[field + "offered"], "số frame ngoài miền")
    require(row["state_mb"] == plan["copied_mb"] >= row["wrong_mb"] == plan["wrong_mb"] >= 0,
            "state hoặc byte nhầm đích sai")
    require(min(row["path_bytes"], row["fifo_bytes"]) >= 0, "byte payload âm")
    counted = row["state_mb"] + (row["path_bytes"] + row["fifo_bytes"]) / 1_000_000
    require(isclose(counted, row["inter_edge_mb"]), "tổng byte sai")
    require(row["service_freeze_ms"] == (plan["end_break"] - plan["commit"]) / 2, "freeze sai")


def audit_cell(path, totals, counts, hint_seeds):
    groups = read_raw(path)
    header = groups["cell"]
    cell = header["cell"]
    require(path.name == cell + ".jsonl.gz", cell)
    cfg = header["configuration"]
    main = cfg["panel"] == "main"
    require((header["region"] == "sourced_profiles") == main, (cell, "nhãn miền"))
    if main:
        hint_class, accuracy = ("misc", .924) if cfg["speed"] == 3 else ("driving", .929)
        require((cfg["size"], cfg["dynamic"]) == MAIN_PROFILES[cfg["profile"]]
                and (cfg["bw"], cfg["lead"], cfg["burst"], cfg["rivals"], cfg["interruption"]) == (1, 100, 0, 1, 20)
                and (cfg["trace_class"], cfg["accuracy"]) == (hint_class, accuracy)
                and cfg["cross"] in (2, 5, 10), (cell, "ngoài cấu hình miền chính"))
    counts["main_cells" if main else "sensitivity_cells"] += 1
    episode_keys = set(product(("train",), TRAIN)) | set(product(("pilot",), PILOT))
    pilot_keys = set(product(("pilot",), PILOT, WINDOWS))
    candidates = groups["candidate"]
    require(groups["episode"].keys() == episode_keys, (cell, "seed"))
    require(candidates.keys() == {(*key, w) for key, w in product(episode_keys, WINDOWS)}, cell)
    require(groups["oracle"].keys() == pilot_keys, (cell, "oracle rows"))
    require(groups["sanity"].keys() == {key[:2] for key in pilot_keys}, (cell, "sanity rows"))
    require(len({row["radio_sha256"] for row in groups["episode"].values()}) == len(episode_keys),
            (cell, "chữ ký radio trùng giữa seed"))
    for key, row in groups["episode"].items():
        counts[f"{key[0]}_episodes"] += 1
        counts[f"{key[0]}_wrong_episodes"] += not row["hint_correct"]
        if not row["hint_correct"]:
            hint_seeds[key[0]].add(key[1])

    train = [candidates["train", seed, 200] for seed in TRAIN]
    tuned = {arm: select(grid, train) for arm, grid in GRID.items()}
    saved = {arm: (saved_arm, tuple(knobs)) for arm, (saved_arm, knobs)
             in groups["tuned"]["configurations"].items()}
    require(tuned == saved, (cell, tuned, saved))
    counts["train_choices"] += len(tuned)

    for (split, seed, window), scores in candidates.items():
        require(scores.keys() == ORDER.keys(), (cell, split, seed, window, "menu không đủ"))
        reference = scores[tuned["L1"] if split == "pilot" else GRID["L1"][0]]
        for row in scores.values():
            check_row(row, reference)
            counts["candidate_rows"] += 1
            if window == 100:
                wide = candidates[split, seed, 200][row["arm"], tuple(row["knobs"])]
                require(row["plan"] == wide["plan"], (cell, seed, "plan đổi theo cửa sổ"))
                for field in ("met", "rival_met", "offered", "rival_offered"):
                    require(row[field] <= wide[field], (cell, seed, field, "cửa sổ lồng nhau"))
        if split == "pilot":
            oracle = groups["oracle"][split, seed, window]
            check_row(oracle, reference)
            margin = oracle["met"] - max(row["met"] for row in scores.values())
            require(margin >= 0, (cell, seed, window, "oracle dưới ứng viên"))
            counts["oracle_comparisons"] += len(scores)
            if main:
                counts["main_oracle_comparisons"] += len(scores)
            counts["oracle_windows_above_arm_menu"] += margin > 0

    for (split, seed), sanity in groups["sanity"].items():
        margins = [groups["oracle"][split, seed, w]["met"] - row["met"]
                   for w in WINDOWS for row in candidates[split, seed, w].values()]
        require(sanity["minimum_margin"] == min(margins), (cell, seed, "minimum_margin"))
        require(sanity["comparisons"] == len(margins), (cell, seed, "comparisons"))
        require(sanity["menu"] == sanity["scored"] + sanity["pruned"], (cell, seed, "menu count"))
        for field in ("menu", "scored", "pruned"):
            counts["oracle_" + field] += sanity[field]

    for window in WINDOWS:
        episodes = [candidates["pilot", seed, window] for seed in PILOT]
        best = select([tuned[arm] for arm in PUBLISHED], episodes)
        static = select(ORDER, episodes)
        chosen = {arm: [scores[key] for scores in episodes] for arm, key in tuned.items()}
        chosen["best_published"] = [scores[best] for scores in episodes]
        chosen["best_static"] = [scores[static] for scores in episodes]
        chosen["best_per_seed"] = [scores[select(ORDER, [scores])] for scores in episodes]
        chosen["oracle"] = [groups["oracle"]["pilot", seed, window] for seed in PILOT]
        print(cell, f"W{window}", f"offered={sum(row['offered'] for row in chosen['oracle'])}",
              " ".join(f"{arm}={sum(row['met'] for row in rows)}" for arm, rows in chosen.items()),
              f"best_arm={best[0]}")
        for arm, rows in chosen.items():
            totals[main, window, arm].extend(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raw", type=Path, nargs="?", default=RAW)
    args = parser.parse_args()
    totals, counts, hint_seeds = defaultdict(list), Counter(), defaultdict(set)
    for path in sorted(args.raw.glob("*.jsonl.gz")):
        audit_cell(path, totals, counts, hint_seeds)
    require((counts["main_cells"], counts["sensitivity_cells"]) == (5, 2), "thiếu hoặc dư cell pilot")
    print("\nregion window arm met offered episodes met_per_ho miss_pct rival_met rival_offered rival_loss_pp")
    for (in_main, window, arm), rows in sorted(totals.items(), key=lambda item: not item[0][0]):
        met, offered, rival_met, rival_offered = (sum(row[name] for row in rows)
                                                 for name in ("met", "offered", "rival_met", "rival_offered"))
        loss = mean(100 * (r["rival_reference_met"] - r["rival_met"]) / r["rival_offered"] for r in rows)
        print("main" if in_main else "sensitivity", window, arm, met, offered, len(rows),
              f"{met/len(rows):.3f}", f"{100*(offered-met)/offered:.5f}", rival_met, rival_offered, f"{loss:.6f}")
        if in_main and window == 200 and arm in EXPECTED:
            require((met, offered) == (EXPECTED[arm], 709), (arm, met, offered, EXPECTED[arm]))
    print("\n" + " ".join(f"{key}={value}" for key, value in sorted(counts.items())))
    print(f"wrong_train_seeds={sorted(hint_seeds['train'])} wrong_pilot_seeds={sorted(hint_seeds['pilot'])}")
    print("PASS W200 8/8 expected totals")


if __name__ == "__main__":
    main()
