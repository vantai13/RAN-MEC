"""Tune on W200 and score the saved ladder or M3 replay on common episodes."""

import argparse
from collections import Counter, defaultdict
import csv
from fractions import Fraction
import gzip
import json
from pathlib import Path

ARMS = ("L0", "L1", "L2", "L3", "L4", "L5")
BASES = ("L4", "L5")
FALLBACKS = ("cold", "stay", "pre1", "pre2", "pre3")
BRANCHES = ("correct", "wrong")
WINDOWS = (100, 200)
TRAIN = tuple(range(18000, 18010))
PILOT = (88100, 88101)
EXPLORE = tuple(range(58000, 58010))
SWEEP = ("0.5", "0.6", "0.7", "0.8", "0.9", "Fig9")
METRICS = ("met", "offered", "rival_met", "rival_offered", "wrong_mb",
           "inter_edge_mb", "blocking_ms", "service_freeze_ms", "early_freeze_ms")
PRESELECT = TRAIN[:4]
CALIBRATION = TRAIN[4:]


def name(key):
    return key[0] + ":" + "/".join(map(str, key[1]))


def write_csv(path, rows):
    with path.open("x", newline="") as output:
        writer = None
        for row in rows:
            if writer is None:
                writer = csv.DictWriter(output, fieldnames=list(row))
                writer.writeheader()
            writer.writerow(row)


def read_cell(path, eval_seeds, train_seeds=TRAIN):
    with gzip.open(path, "rt") as source:
        cell = json.loads(next(source))
        if cell["kind"] != "cell" or path.name != cell["cell"] + ".jsonl.gz":
            raise ValueError(f"Metadata does not match {path}")
        expected = set(train_seeds) | set(eval_seeds)
        rows = defaultdict(dict)
        for line in source:
            row = json.loads(line)
            kind = row["kind"]
            if kind not in ("candidate", "extended_oracle", "union_oracle"):
                continue
            seed = row["seed"]
            if seed not in expected or (row["split"] == "train") != (seed in train_seeds):
                raise ValueError(f"Unexpected seed or split in {path}: {seed}")
            arm = row["arm"]
            if kind == "candidate" and arm not in ARMS and not arm.startswith("H-"):
                continue
            key = (arm, tuple(row["knobs"])) if kind == "candidate" else (kind, ())
            episode = rows[seed, row["branch"], row["window_ms"]]
            if key in episode:
                raise ValueError((path, seed, key, "duplicate"))
            episode[key] = row
    if set(rows) != {(s, b, w) for s in expected for b in BRANCHES for w in WINDOWS}:
        raise ValueError(f"Missing or unexpected episode in {path}")
    published = tuple(k for k in rows[train_seeds[0], "correct", 200] if k[0] in ARMS)
    if Counter(k[0] for k in published) != dict.fromkeys(ARMS, 24):
        raise ValueError(f"Incomplete published menu in {path}")
    published_set = set(published)
    for (seed, branch, window), group in rows.items():
        if {k for k in group if k[0] in ARMS} != published_set:
            raise ValueError((path, seed, branch, window, "published menu differs"))
        if len({(r["offered"], r["rival_offered"]) for r in group.values()}) != 1:
            raise ValueError((path, seed, branch, window, "cohort differs"))
        oracle_key = ("union_oracle", ()) if ("union_oracle", ()) in group else ("extended_oracle", ())
        if oracle_key in group:
            oracle = group[oracle_key]
            if not max(r["met"] for r in group.values()) <= oracle["met"] <= oracle["oracle_upper_bound"] <= oracle["offered"]:
                raise ValueError((path, seed, branch, window, "oracle dominance"))
    return cell, rows, published


def rank(menu, rows, seeds, accuracy):
    """Input order supplies the ladder's final tie break."""
    weights = (accuracy.numerator, accuracy.denominator - accuracy.numerator)

    def score(key):
        return tuple(sum(weight * sum(rows[s, branch, 200][key][field] for s in seeds)
                         for branch, weight in zip(BRANCHES, weights, strict=True))
                     for field in ("met", "rival_met"))

    return max(menu, key=score)


def select_published(rows, menu, seeds, accuracy):
    selected = {arm: rank([key for key in menu if key[0] == arm], rows, seeds, accuracy)
                for arm in ARMS}
    selected["T"] = rank(sorted(selected.values(), key=menu.index), rows, seeds, accuracy)
    return selected


def base_choices(rows, menu, seeds, accuracy):
    return {arm: rank([key for key in menu if key[0] == arm], rows, seeds, accuracy)
            for arm in BASES}


def hedge_menu(bases):
    return tuple((f"H-{arm}-{fallback}", bases[arm][1])
                 for arm in BASES for fallback in FALLBACKS)


def report_rows(cell, rows, menu, eval_seeds, train_seeds):
    fig9 = Fraction(str(cell["configuration"]["accuracy"]))
    has_hedge = any(k[0].startswith("H-") for k in rows[train_seeds[0], "wrong", 200])
    # Reserve four train seeds for base selection in CV, then leave one out among
    # the remaining six for fallback selection. Evaluation uses all ten for fallback.
    if has_hedge:
        if tuple(train_seeds) != TRAIN:
            raise ValueError("M3 CV requires its ten train seeds")
        eval_bases = base_choices(rows, menu, train_seeds, fig9)
        cv_bases = base_choices(rows, menu, PRESELECT, fig9)
        methods = set(hedge_menu(eval_bases)) | set(hedge_menu(cv_bases))
        if len(methods) > 24 or any({k for k in d if k[0].startswith("H-")} != methods
                                   for d in rows.values()):
            raise ValueError("M3 raw menu differs from train-selected search")
    else:
        eval_bases = cv_bases = {}

    folds = [("train_loso", s, tuple(t for t in train_seeds if t != s)) for s in train_seeds]
    if has_hedge:
        folds.extend(("train_hedge_loso", s, tuple(t for t in train_seeds if t != s)) for s in CALIBRATION)
    folds.extend(("pilot" if tuple(eval_seeds) == PILOT else "evaluation", s, tuple(train_seeds))
                 for s in eval_seeds)
    for split, seed, fit in folds:
        in_cv = split == "train_hedge_loso"
        for p in SWEEP:
            accuracy = fig9 if p == "Fig9" else Fraction(p)
            default = select_published(rows, menu, fit, accuracy)
            hedges = {}
            if has_hedge and split != "train_loso":
                hedges = {
                    "H-" + arm + "-base": key
                    for arm, key in (cv_bases if in_cv else eval_bases).items()
                }
                hmenu = hedge_menu(cv_bases if in_cv else eval_bases)
                hfit = tuple(s for s in CALIBRATION if s != seed) if in_cv else fit
                hedges.update({k[0]: k for k in hmenu})
                for arm in BASES:
                    hedges["H-" + arm] = rank([k for k in hmenu if k[0].startswith("H-" + arm + "-")],
                                              rows, hfit, accuracy)
                hedges["H"] = rank(hmenu, rows, hfit, accuracy)
            for branch, weight in zip(BRANCHES, (accuracy, 1-accuracy), strict=True):
                b_fit = rank(menu, rows, fit, Fraction(branch == "correct"))
                b_retuned = rank(sorted((default[a] for a in ARMS), key=menu.index),
                                 rows, fit, Fraction(branch == "correct"))
                for window in WINDOWS:
                    episode = rows[seed, branch, window]
                    b = max(menu, key=lambda k: (episode[k]["met"], episode[k]["rival_met"]))
                    picks = {**default, "B_train": b_fit, "B_retuned_train": b_retuned, "B": b, **hedges}
                    if ("extended_oracle", ()) in episode:
                        picks["O"] = ("extended_oracle", ())
                    if ("union_oracle", ()) in episode:
                        picks["O_union"] = ("union_oracle", ())
                    for policy, key in picks.items():
                        row = episode[key]
                        yield dict(cell=cell["cell"], region=cell["region"],
                                   panel=cell["configuration"]["panel"], profile=cell["configuration"]["profile"],
                                   cross_ms=cell["configuration"]["cross"], budget_ms=cell["configuration"]["budget"],
                                   oracle_scope=("union_oracle", ()) in episode,
                                   split=split, seed=seed, p=p, accuracy=float(accuracy),
                                   window_ms=window, branch=branch, weight=float(weight),
                                   policy=policy, choice=row.get("choice", name(key)),
                                   **{field: row[field] for field in METRICS},
                                   oracle_upper_bound=row.get("oracle_upper_bound"),
                                   oracle_exact=row.get("oracle_exact"))


def aggregate(records):
    groups = defaultdict(list)
    for row in records:
        label = [row[k] for k in ("split", "p", "window_ms", "policy")]
        scopes = [("cell", row["cell"]), ("region", row["region"]), ("all", "all")]
        if row["region"] != "sourced_profiles":
            scopes.append(("region", "all_sensitivity"))
        if row["panel"] == "main" and row["region"] == "sourced_profiles" and row["profile"] == "carmap54":
            scopes.append(("regime", "main_largest_state"))
        if row["panel"] == "radio_stress":
            scopes.append(("regime", "radio_stress"))
        if row["profile"] == "sim100":
            scopes.append(("regime", "sim100"))
        if row["region"] != "sourced_profiles" and "_b1_" in row["cell"]:
            scopes.append(("regime", "sensitivity_1_gbps"))
        if row.get("oracle_scope"):
            scopes.extend((("oracle_region", row["region"]), ("oracle_region", "all_oracle_cells")))
        for scope in scopes:
            groups[(*scope, *label, row["branch"])].append(row)
            groups[(*scope, *label, "weighted")].append(row)

    for (scope, group, split, p, window, policy, branch), rows in sorted(groups.items()):
        weighted = branch == "weighted"
        n = len({(row["cell"], row["seed"]) for row in rows})
        if len(rows) != n * (2 if weighted else 1):
            raise ValueError((scope, group, split, p, window, policy, branch, "unpaired"))

        def total(field):
            rows_with_field = [r for r in rows if r[field] is not None]
            if not rows_with_field and field != "blocking_ms":
                return None
            return sum((r["weight"] if weighted else 1.) * r[field] for r in rows_with_field)

        values = {field: total(field) for field in (*METRICS, "oracle_upper_bound")}
        blocking_n = sum(r["weight"] if weighted else 1 for r in rows if r["blocking_ms"] is not None)
        yield dict(scope=scope, group=group, split=split, p=p, window_ms=window, policy=policy,
                   branch=branch, handovers=n, **values, frames_per_ho=values["met"]/n,
                   wrong_mb_per_ho=values["wrong_mb"]/n, inter_edge_mb_per_ho=values["inter_edge_mb"]/n,
                   blocking_ms_per_ho=values["blocking_ms"]/n, blocking_handovers=blocking_n,
                   blocking_ms_per_migrated_ho=values["blocking_ms"]/blocking_n if blocking_n else None,
                   oracle_inexact=sum(r["oracle_exact"] is False for r in rows) if policy.startswith("O") else None,
                   choices=json.dumps(dict(Counter(r["choice"] for r in rows)), sort_keys=True))


def wrong_branch_winners(records):
    groups = defaultdict(dict)
    for row in records:
        if row["branch"] == "wrong" and row["policy"] in (*ARMS, "T", "B_train", "B_retuned_train", "B", "O"):
            group = tuple(row[k] for k in ("cell", "split", "p", "window_ms"))
            groups[group].setdefault(row["policy"], []).append(row)
    for (cell, split, p, window), policies in sorted(groups.items()):
        totals = {policy: sum(r["met"] for r in rows) for policy, rows in policies.items()}
        best_met = max(totals[policy] for policy in ARMS)
        n = len(policies["T"])
        yield dict(cell=cell, split=split, p=p, window_ms=window, handovers=n,
                   offered=sum(r["offered"] for r in policies["T"]), t_met=totals["T"],
                   **{policy + "_met": totals[policy] for policy in ARMS},
                   leading_tuned_arms=",".join(a for a in ARMS if totals[a] == best_met),
                   leading_tuned_minus_t_frames_per_ho=(best_met-totals["T"])/n,
                   b_train_met=totals["B_train"], b_retuned_train_met=totals["B_retuned_train"],
                   b_met=totals["B"], o_met=totals.get("O"))


def hedge_comparisons(records):
    by_episode = defaultdict(dict)
    for row in records:
        if row["branch"] == "wrong" and row["p"] == "Fig9" and (
            row["policy"].startswith("H-") or row["policy"] == "T"
        ):
            key = tuple(row[k] for k in ("cell", "split", "seed", "window_ms"))
            by_episode[key][row["policy"]] = row
    for (cell, split, seed, window), rows in sorted(by_episode.items()):
        for key, row in rows.items():
            if not key.startswith("H-") or key.endswith("-base"):
                continue
            matched = rows["-".join(key.split("-")[:2]) + "-base"]
            yield dict(cell=cell, region=row["region"], split=split, seed=seed, window_ms=window,
                       policy=key, choice=row["choice"], offered=row["offered"],
                       cross_ms=row["cross_ms"], budget_ms=row["budget_ms"],
                       below_budget=(row["cross_ms"] + 3 < row["budget_ms"]),
                       met=row["met"], matched_base_met=matched["met"], t_met=rows["T"]["met"],
                       gain_vs_base=row["met"]-matched["met"], wrong_mb=row["wrong_mb"],
                       inter_edge_delta_mb=row["inter_edge_mb"]-matched["inter_edge_mb"],
                       freeze_delta_ms=row["service_freeze_ms"]-matched["service_freeze_ms"],
                       blocking_ms=row["blocking_ms"], matched_base_blocking_ms=matched["blocking_ms"])


def score(raw, output, eval_seeds):
    files = sorted(raw.glob("*.jsonl.gz"))
    if not files:
        raise ValueError(f"No raw cells in {raw}")
    records = []
    for file in files:
        cell, rows, menu = read_cell(file, eval_seeds)
        records.extend(report_rows(cell, rows, menu, eval_seeds, TRAIN))
    output.mkdir(parents=True, exist_ok=False)
    write_csv(output / "episodes.csv", records)
    write_csv(output / "summary.csv", aggregate(records))
    write_csv(output / "wrong_per_cell.csv", wrong_branch_winners(records))
    if any(r["policy"].startswith("H-") for r in records):
        write_csv(output / "mechanism.csv", hedge_comparisons(records))
    print(f"PASS scored {len(files)} cells and wrote {len(records)} episode-policy records to {output}", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raw", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--set", choices=("pilot", "explore"), required=True)
    args = parser.parse_args()
    score(args.raw, args.output, PILOT if args.set == "pilot" else EXPLORE)


if __name__ == "__main__":
    main()
