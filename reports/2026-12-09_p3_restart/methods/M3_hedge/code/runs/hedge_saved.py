"""Recover L4 continuations whose post-HO states exist in the saved ladder raw.

L4 has no pre-HO service freeze or competing shared-link transmission in this
harness. Its discarded prefix ends at HO. Thus, with the same radio timeline,
L0/L2 supply the suffix scores and L4 supplies the discarded state bytes.
"""

import argparse
from fractions import Fraction
from pathlib import Path

from runs.hedge_score import (BRANCHES, FALLBACKS, METRICS, PILOT, SWEEP, TRAIN, WINDOWS,
                              aggregate, name, rank, read_cell, select_published, write_csv)


RADIO_FIELDS = ("ho", "resume", "rlf", "target_out", "target_back")


def wrong_suffix(episode, base, fallback, menu):
    raw = episode[base]
    if fallback == "cold" or raw["hint_slot"] is None:
        return dict(raw), base
    key = ("L0", base[1]) if fallback == "stay" else ("L2", (*base[1], int(fallback[-1])))
    control = episode[key]
    for field in RADIO_FIELDS:
        if control["plan"][field] != raw["plan"][field]:
            raise ValueError((key, base, field, "radio differs"))
    if raw["plan"]["early_freeze"] is not None or raw["plan"]["input_transfers"]:
        raise ValueError((base, "L4 has pre-HO work other than state"))
    assert key in menu
    return dict(control, wrong_mb=raw["wrong_mb"],
                inter_edge_mb=control["inter_edge_mb"] + raw["wrong_mb"]), key


def score_cell(cell, rows, menu):
    fig9 = Fraction(str(cell["configuration"]["accuracy"]))
    full = [k for k in menu if k[0] == "L4"]
    shared = [k for k in full if ("L2", (*k[1], 1)) in menu]
    assert len(shared) == 8
    configuration = cell["configuration"]
    folds = [("train_loso", s, tuple(t for t in TRAIN if t != s)) for s in TRAIN]
    folds.extend(("pilot", s, TRAIN) for s in PILOT)
    for split, seed, fit in folds:
        for p in SWEEP:
            accuracy = fig9 if p == "Fig9" else Fraction(p)
            default = select_published(rows, menu, fit, accuracy)
            methods = {}
            for track, pool, fallbacks in (("full", full, FALLBACKS[:2]), ("shared", shared, FALLBACKS)):
                base = rank(pool, rows, fit, fig9)
                synthetic = {
                    (s, branch, 200): {
                        (fallback, ()): (rows[s, branch, 200][base] if branch == "correct"
                                         else wrong_suffix(rows[s, branch, 200], base, fallback, menu)[0])
                        for fallback in fallbacks
                    }
                    for s in fit for branch in BRANCHES
                }
                picked = rank([(fallback, ()) for fallback in fallbacks], synthetic, fit, accuracy)[0]
                methods.update({f"saved_L4_{track}_{f}": (base, f) for f in fallbacks})
                methods[f"saved_L4_{track}"] = (base, picked)
                methods[f"saved_L4_{track}_base"] = (base, "cold")
            methods["saved_L5_cold"] = (rank([k for k in menu if k[0] == "L5"], rows, fit, fig9), "cold")

            for branch, weight in zip(BRANCHES, (accuracy, 1-accuracy), strict=True):
                for window in WINDOWS:
                    episode = rows[seed, branch, window]
                    outputs = {}
                    for policy, (base, fallback) in methods.items():
                        selected, suffix = (episode[base], base) if branch == "correct" else (
                            wrong_suffix(episode, base, fallback, menu))
                        outputs[policy] = (selected, name(base) + "→" + fallback, name(suffix))
                    outputs.update({k: (episode[v], name(v), name(v)) for k, v in default.items()})
                    for policy, (row, choice, suffix) in outputs.items():
                        yield dict(cell=cell["cell"], region=cell["region"], panel=configuration["panel"],
                                   profile=configuration["profile"], split=split, seed=seed, p=p,
                                   accuracy=float(accuracy), window_ms=window, branch=branch, weight=float(weight),
                                   policy=policy, choice=choice, suffix=suffix, cross_ms=configuration["cross"],
                                   budget_ms=configuration["budget"],
                                   **{f: row[f] for f in METRICS}, oracle_upper_bound=None, oracle_exact=None)


def check_prediction(rows):
    controls = {}
    for record in rows:
        if record["p"] != "Fig9" or record["branch"] != "wrong":
            continue
        if record["policy"] not in ("saved_L4_full_stay", "saved_L4_full_base"):
            continue
        key = (record["split"], record["cell"], record["seed"], record["window_ms"])
        controls.setdefault(key, {})[record["policy"]] = record

    for (split, cell, seed, window), records in sorted(controls.items()):
        stay, cold = (records[f"saved_L4_full_{f}"] for f in ("stay", "base"))
        assert stay["wrong_mb"] == cold["wrong_mb"]
        assert stay["service_freeze_ms"] == 0
        yield dict(split=split, cell=cell, seed=seed, window_ms=window, cross_ms=stay["cross_ms"],
                   budget_ms=stay["budget_ms"], offered=stay["offered"],
                   below_budget=(stay["cross_ms"] + 3 < stay["budget_ms"]),
                   stay_met=stay["met"], cold_met=cold["met"], gain=stay["met"]-cold["met"],
                   wrong_mb=stay["wrong_mb"], stay_inter_edge_mb=stay["inter_edge_mb"],
                   cold_inter_edge_mb=cold["inter_edge_mb"], cold_blocking_ms=cold["blocking_ms"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raw", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    records = []
    for file in sorted(args.raw.glob("*.jsonl.gz")):
        cell, rows, menu = read_cell(file, PILOT)
        records.extend(score_cell(cell, rows, menu))
    if not records:
        raise ValueError("No saved raw records")
    args.output.mkdir(parents=True, exist_ok=False)
    write_csv(args.output / "episodes.csv", records)
    write_csv(args.output / "summary.csv", aggregate(records))
    write_csv(args.output / "mechanism.csv", check_prediction(records))
    print(f"PASS reconstructed {len(records)} episode-policy rows from the saved ladder")


if __name__ == "__main__":
    main()
