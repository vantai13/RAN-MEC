"""Score M2 and the fixed ladder menus from paired branch records."""

import argparse
from collections import defaultdict
import csv
from decimal import Decimal
import gzip
import json
from pathlib import Path

from p3m.frugal import M2_OPTIONS, MARGINS, METHOD, select_arm
from p3m.ladder import BRANCHES, MAIN_OPTIONS, OPTIONS, PILOT_SEEDS, PUBLISHED, RADIO, TRAIN_SEEDS
from runs.ladder import label


EXPLORE_SEEDS = tuple(range(58000, 58010))
LAMBDAS = tuple(map(Decimal, ("0", ".125", ".25", ".5", "1", "2", "4", "8")))
EPSILONS = (0, .5)
WINDOWS = (100, 200)
COSTS = ("inter_edge_mb", "wrong_mb", "blocking_ms")
FIELDS = ("met", "offered", "rival_met", "rival_offered", *COSTS, "service_freeze_ms",
          "early_freeze_ms", "state_mb", "replay_input_mb", "path_bytes", "fifo_bytes")
KEYS = (*MAIN_OPTIONS, *M2_OPTIONS)
ORDER = {key: i for i, key in enumerate(KEYS)}
MENUS = {arm: tuple(key for key in MAIN_OPTIONS if key[0] == arm)
         for arm in dict.fromkeys(arm for arm, _ in MAIN_OPTIONS)}
RADIO_CONTROLS = {f"{arm}_shared_radio": tuple((arm, radio) for radio in RADIO)
                  for arm in ("L1", "L4")}
METHOD_MENUS = {METHOD: M2_OPTIONS, **{
    f"M2_{gate}": tuple(key for key in M2_OPTIONS if key[1][-1] == gate) for gate, _ in MARGINS
}}


def fmt_lambda(value):
    return format(value.normalize(), "f")


def write_csv(path, rows):
    if not rows:
        return
    fields = tuple(dict.fromkeys(field for row in rows for field in row))
    with path.open("w", newline="") as output:
        writer = csv.DictWriter(output, fields)
        writer.writeheader()
        writer.writerows(rows)


def read_cell(path, evaluation, eval_split):
    """Load complete paired seed records and reproduce the gate from saved observations."""
    candidates = defaultdict(dict)
    oracles = defaultdict(dict)
    logged_gates = {}
    observations = {}
    wanted = set(TRAIN_SEEDS) | set(evaluation)
    with gzip.open(path, "rt") as raw:
        header = json.loads(next(raw))
        if header["kind"] != "cell":
            raise ValueError(f"Invalid header in {path}")
        for line in raw:
            row = json.loads(line)
            seed = row.get("seed")
            if seed not in wanted:
                continue
            if row["split"] != ("train" if seed in TRAIN_SEEDS else eval_split):
                raise ValueError(f"Split mismatch for {seed} in {path}")
            kind = row["kind"]
            if kind == "episode":
                if seed in observations:
                    raise ValueError(f"Duplicate episode {seed} in {path}")
                observations[seed] = row["observations"]
            elif kind in ("candidate", "copy_based_oracle", "extended_oracle"):
                coordinate = seed, row["branch"], row["window_ms"]
                if kind == "candidate":
                    key = row["arm"], tuple(row["knobs"])
                    if key not in ORDER:
                        continue
                    if key in candidates[coordinate]:
                        raise ValueError(f"Duplicate candidate {coordinate}/{key}")
                    candidates[coordinate][key] = {field: row[field] for field in FIELDS}
                    if key in M2_OPTIONS:
                        logged_gates[coordinate, key] = row["selected_arm"]
                else:
                    if kind in oracles[coordinate]:
                        raise ValueError(f"Duplicate oracle {coordinate}/{kind}")
                    oracles[coordinate][kind] = {field: row[field] for field in
                                                (*FIELDS, "oracle_upper_bound", "oracle_exact")}
    if set(observations) != wanted:
        raise ValueError(f"Missing episode observations in {path}")
    gate_arms = {}
    checks = defaultdict(int)
    for seed in sorted(wanted):
        for key in M2_OPTIONS:
            radio = key[1][:2]
            snapshot = observations[seed][label(("L4", radio))]["hint"]
            marginal = None if snapshot is None else snapshot["a3_margin_db"]
            gate_arms[seed, key] = select_arm(marginal, key[1][-1])
        for branch in BRANCHES:
            for window in WINDOWS:
                coordinate = seed, branch, window
                rows = candidates[coordinate]
                if not set(MAIN_OPTIONS).issubset(rows):
                    raise ValueError(f"Incomplete ranked menu {coordinate} in {path}")
                if any(key in rows for key in M2_OPTIONS) and not all(key in rows for key in M2_OPTIONS):
                    raise ValueError(f"Incomplete mechanism menu {coordinate} in {path}")
                for key in M2_OPTIONS:
                    arm = gate_arms[seed, key]
                    expected = rows[arm, key[1][:2]]
                    if key in rows:
                        if rows[key] != expected or logged_gates[coordinate, key] != arm:
                            raise ValueError(f"Gate replay mismatch {coordinate}/{key}")
                        checks["materialized_gate_matches"] += 1
                    rows[key] = expected
                    checks["gate_replays"] += 1
                cohort = {(r["offered"], r["rival_offered"]) for r in rows.values()}
                if len(cohort) != 1:
                    raise ValueError(f"Changed frame cohort {coordinate}")
                copy_menu = (*OPTIONS, *M2_OPTIONS)
                for kind, menu in (("copy_based_oracle", copy_menu),
                                   ("extended_oracle", KEYS)):
                    oracle_required = (eval_split == "pilot" or header.get("has_oracle", False))
                    if oracle_required and seed in evaluation and kind not in oracles[coordinate]:
                        raise ValueError(f"Missing {kind} for {coordinate}")
                    if kind in oracles[coordinate]:
                        oracle = oracles[coordinate][kind]
                        if ((oracle["offered"], oracle["rival_offered"]) not in cohort
                                or not 0 <= oracle["met"] <= oracle["oracle_upper_bound"] <= oracle["offered"]
                                or oracle["oracle_exact"] != (oracle["met"] == oracle["oracle_upper_bound"])):
                            raise ValueError(f"Invalid oracle certificate {coordinate}")
                        for key in menu:
                            if rows[key]["met"] > oracle["met"]:
                                raise ValueError(f"{kind} loses to {key} on {coordinate}")
                            checks[kind + "_comparisons"] += 1
                            if key in M2_OPTIONS:
                                checks[kind + "_m2_comparisons"] += 1
    return header, candidates, oracles, gate_arms, checks


def training_values(candidates, seeds, p):
    values = {}
    for key in KEYS:
        frames = rival = 0
        mb = Decimal(0)
        for seed in seeds:
            for branch, weight in zip(BRANCHES, (p, 1000 - p), strict=True):
                r = candidates[seed, branch, 200][key]
                frames += weight * r["met"]
                rival += weight * r["rival_met"]
                mb += weight * Decimal(str(r["inter_edge_mb"]))
        values[key] = frames, mb, rival
    return values


def tuned(values, penalty):
    def objective(key):
        frames, mb, rival = values[key]
        return frames - penalty * mb, rival, -ORDER[key]

    picks = {arm: max(menu, key=objective)
             for arm, menu in (MENUS | METHOD_MENUS | RADIO_CONTROLS).items()}
    picks["T_lambda"] = max((picks[arm] for arm in PUBLISHED), key=objective)
    picks["ranked_lambda"] = max(MAIN_OPTIONS, key=objective)
    return picks


class Total:
    def __init__(self):
        self.n = 0
        self.blocking_n = 0.
        self.fields = dict.fromkeys(FIELDS, 0.)
        self.correct_frames = 0
        self.wrong_frames = 0
        self.wrong_mb_conditional = 0.
        self.oracle_upper_bound = 0.
        self.oracle_exact = 0.
        self.choices = set()

    def add(self, pair, p, key=None):
        self.n += 1
        self.correct_frames += pair[0]["met"]
        self.wrong_frames += pair[1]["met"]
        self.wrong_mb_conditional += pair[1]["wrong_mb"]
        if key is not None:
            self.choices.add(label(key))
        for r, weight in zip(pair, (p / 1000, (1000 - p) / 1000), strict=True):
            self.blocking_n += weight * (r["blocking_ms"] is not None)
            for f in FIELDS:
                self.fields[f] += weight * (r[f] or 0)
            if "oracle_upper_bound" in r:
                self.oracle_upper_bound += weight * r["oracle_upper_bound"]
                self.oracle_exact += weight * r["oracle_exact"]

    def merge(self, other):
        self.n += other.n
        self.correct_frames += other.correct_frames
        self.wrong_frames += other.wrong_frames
        self.wrong_mb_conditional += other.wrong_mb_conditional
        self.blocking_n += other.blocking_n
        self.oracle_upper_bound += other.oracle_upper_bound
        self.oracle_exact += other.oracle_exact
        self.choices.update(other.choices)
        for f in FIELDS:
            self.fields[f] += other.fields[f]

    def columns(self, prefix=""):
        columns = {"handovers": self.n, "blocking_handovers": self.blocking_n,
                   "met_total": self.fields["met"], "offered_total": self.fields["offered"],
                   "rival_met_total": self.fields["rival_met"], "rival_offered_total": self.fields["rival_offered"],
                   "correct_frames_per_ho": self.correct_frames / self.n,
                   "wrong_frames_per_ho": self.wrong_frames / self.n,
                   "wrong_mb_conditional_per_ho": self.wrong_mb_conditional / self.n,
                   **{f: self.fields[f] / self.n for f in FIELDS},
                   "blocking_ms_migrating_only": (self.fields["blocking_ms"] / self.blocking_n
                                                   if self.blocking_n else None),
                   "choices": " ".join(sorted(self.choices))}
        if self.oracle_upper_bound:
            columns["oracle_upper_bound_per_ho"] = self.oracle_upper_bound / self.n
            columns["oracle_exact_weighted_ho"] = self.oracle_exact
        return {prefix + k: v for k, v in columns.items()}


def paired(candidates, seed, window, key):
    return tuple(candidates[seed, branch, window][key] for branch in BRANCHES)


def point_totals(candidates, seeds, window, p):
    result = {key: Total() for key in MAIN_OPTIONS}
    for seed in seeds:
        for key, total in result.items():
            total.add(paired(candidates, seed, window, key), p, key)
    return result


def frontier(xs, cost, score):
    """Keep equal points and remove only strict Pareto domination."""
    ordered = sorted(xs, key=lambda key: (round(cost(key), 10), -round(score(key), 10)))
    best_frame, best_cost = float("-inf"), float("-inf")
    for key in ordered:
        frame, price = round(score(key), 10), round(cost(key), 10)
        if frame > best_frame or (frame == best_frame and price == best_cost):
            best_frame, best_cost = frame, price
            yield key


def cheapest(points, reference, epsilon):
    floor = reference.fields["met"] / reference.n - epsilon
    eligible = (key for key, row in points.items() if row.fields["met"] / row.n >= floor - 1e-10)
    return min(eligible, key=lambda key: (round(points[key].fields["inter_edge_mb"], 10),
                                          -round(points[key].fields["met"], 10),
                                          -round(points[key].fields["rival_met"], 10), ORDER[key]),
               default=None)


def deltas(comparison, baseline):
    frame = (comparison.fields["met"] / comparison.n - baseline.fields["met"] / baseline.n)
    mb = (baseline.fields["inter_edge_mb"] / baseline.n -
          comparison.fields["inter_edge_mb"] / comparison.n)
    mb0 = baseline.fields["inter_edge_mb"] / baseline.n
    return dict(delta_frames_per_ho=frame, saved_mb_per_ho=mb,
                saved_pct=100 * mb / mb0 if mb0 else None)


def scopes(header):
    cell = header["configuration"]
    if header["region"] == "sourced_profiles":
        return ("all", "main_carmap")
    return ("all", "sensitivity", f"sensitivity_{cell['profile'].rstrip('0123456789')}")


def mechanism_check(candidates, seed, window, key, arm, gate_checks):
    l4_ok, l4_wrong = paired(candidates, seed, window, ("L4", key[1][:2]))
    l1_ok, l1_wrong = paired(candidates, seed, window, ("L1", key[1][:2]))
    m2_ok, m2_wrong = paired(candidates, seed, window, key)
    gate_checks["mechanism_checks"] += 1
    if l4_wrong["blocking_ms"] != l1_wrong["blocking_ms"]:
        raise ValueError("Cold fallback at the same radio should retain wrong-branch blocking")
    expected_skip = l4_wrong["wrong_mb"] if arm == "L1" else 0
    if abs(l4_wrong["wrong_mb"] - m2_wrong["wrong_mb"] - expected_skip) > 1e-10:
        raise ValueError("Wrong-target bytes are inconsistent with the gate choice")
    return {
        "l4_advantage_correct_frames": l4_ok["met"] - l1_ok["met"],
        "l4_advantage_correct_blocking_ms": l1_ok["blocking_ms"] - l4_ok["blocking_ms"],
        "l4_wrong_mb": l4_wrong["wrong_mb"],
        "wrong_mb_avoided": expected_skip,
        "wrong_inter_edge_mb_avoided": l4_wrong["inter_edge_mb"] - m2_wrong["inter_edge_mb"],
        "correct_frames_lost": l4_ok["met"] - m2_ok["met"],
        "correct_rival_frames_lost": l4_ok["rival_met"] - m2_ok["rival_met"],
        "wrong_frames_lost": l4_wrong["met"] - m2_wrong["met"],
        "wrong_rival_frames_lost": l4_wrong["rival_met"] - m2_wrong["rival_met"],
        "wrong_blocking_change_ms": m2_wrong["blocking_ms"] - l4_wrong["blocking_ms"],
    }


def build_cell(header, candidates, oracles, gate_arms, checks, evaluation, eval_split):
    cell = header["cell"]
    p = round(1000 * header["configuration"]["accuracy"])
    points, episode_rows, frontiers, mechanism, oracle_pairs = [], [], [], [], []
    scores = defaultdict(Total)
    parity = defaultdict(Total)
    for split, seeds in (("train_cv", TRAIN_SEEDS), (eval_split, evaluation)):
        if not seeds:
            continue
        for seed in seeds:
            train = tuple(s for s in TRAIN_SEEDS if split != "train_cv" or s != seed)
            numbers = training_values(candidates, train, p)
            w100_train = point_totals(candidates, train, 100, p)
            w200_train = point_totals(candidates, train, 200, p)
            t = tuned(numbers, Decimal(0))["T_lambda"]
            selected_m2 = {}
            for penalty in LAMBDAS:
                penalty_label = fmt_lambda(penalty)
                picks = tuned(numbers, penalty)
                selected_m2[penalty_label] = picks[METHOD]
                same_radio_l4 = ("L4", picks[METHOD][1][:2])
                for policy, key in (picks | {"T": t, "L4_at_M2_radio": same_radio_l4}).items():
                    for window in WINDOWS:
                        pair = paired(candidates, seed, window, key)
                        scores[split, window, penalty_label, policy].add(pair, p, key)
                        if policy in METHOD_MENUS or policy in ("T", "T_lambda"):
                            for branch, row in zip(BRANCHES, pair, strict=True):
                                episode_rows.append(dict(cell=cell, split=split, seed=seed, window_ms=window,
                                                         penalty=penalty_label, policy=policy,
                                                         choice=label(key), branch=branch,
                                                         selected_arm=gate_arms.get((seed, key), key[0]),
                                                         weight=(p if branch == "correct" else 1000-p)/1000,
                                                         **row))
                        if policy in METHOD_MENUS:
                            actual = gate_arms[seed, key]
                            snapshot = "open" if actual == "L4" else "closed"
                            record = mechanism_check(candidates, seed, window, key, actual, checks)
                            mechanism.append(dict(cell=cell, region=header["region"], split=split,
                                                  seed=seed, window_ms=window, penalty=penalty_label,
                                                  policy=policy, choice=label(key), gate=snapshot, **record))
            for window, train_points in ((100, w100_train), (200, w200_train)):
                pair = paired(candidates, seed, window, t)
                parity[split, window, "baseline", 0].add(pair, p, t)
                for mode, reference in (("train_same_window", train_points), ("train_w200", w200_train)):
                    for epsilon in EPSILONS:
                        chosen = cheapest(reference, reference[t], epsilon)
                        parity[split, window, mode, epsilon].add(
                            paired(candidates, seed, window, chosen), p, chosen)
                for kind in ("copy_based_oracle", "extended_oracle"):
                    pair = tuple(oracles[seed, branch, window].get(kind) for branch in BRANCHES)
                    if all(r is not None for r in pair):
                        scores[split, window, "", kind].add(pair, p)
                        for penalty_label, method_key in selected_m2.items():
                            for branch, oracle in zip(BRANCHES, pair, strict=True):
                                weight = (p if branch == "correct" else 1000-p) / 1000
                                oracle_pairs.append(dict(cell=cell, region=header["region"], split=split,
                                                         seed=seed, window_ms=window, penalty=penalty_label,
                                                         branch=branch, weight=weight, oracle=kind,
                                                         t_met=candidates[seed, branch, window][t]["met"],
                                                         m2_met=candidates[seed, branch, window][method_key]["met"],
                                                         oracle_met=oracle["met"],
                                                         oracle_upper_bound=oracle["oracle_upper_bound"],
                                                         offered=oracle["offered"]))
                    elif any(r is not None for r in pair):
                        raise ValueError(f"Missing paired oracle for {cell}/{seed}/{window}")
        for window in WINDOWS:
            fixed = point_totals(candidates, seeds, window, p)
            baseline = parity[split, window, "baseline", 0]
            for epsilon in EPSILONS:
                key = cheapest(fixed, baseline, epsilon)
                parity[split, window, "hindsight", epsilon] = fixed.get(key, Total())
            for axis in COSTS:
                keep = set(frontier(fixed, lambda k: fixed[k].fields[axis],
                                    lambda k: fixed[k].fields["met"]))
                t_choices = baseline.choices
                for key, total in fixed.items():
                    points.append(dict(cell=cell, split=split, window_ms=window, axis=axis,
                                       key=label(key), pareto=key in keep, t_choice=label(key) in t_choices,
                                       **total.columns()))
                frontiers.append(dict(cell=cell, split=split, window_ms=window, axis=axis,
                                      key="T", pareto="T" in frontier(
                                          [*fixed.keys(), "T"],
                                          lambda k: (baseline if k == "T" else fixed[k]).fields[axis],
                                          lambda k: (baseline if k == "T" else fixed[k]).fields["met"]),
                                      t_choice=True, **baseline.columns()))
    return scores, parity, points + frontiers, episode_rows, mechanism, oracle_pairs


def freeze_from_train(summary):
    candidates = [r for r in summary if r["scope"] == "main_carmap" and r["split"] == "train_cv"
                  and r["window_ms"] == 200 and r["policy"] == METHOD]
    if not candidates:
        return None
    eligible = [r for r in candidates if r["delta_frames_per_ho"] >= -.5 - 1e-10
                and r["saved_mb_per_ho"] > 0]
    if eligible:
        selected = max(eligible, key=lambda r: (r["saved_mb_per_ho"], r["delta_frames_per_ho"],
                                                -Decimal(r["penalty"])))
    else:
        selected = next(r for r in candidates if r["penalty"] == "0")
    return dict(penalty=selected["penalty"], train_parity_with_positive_saving=bool(eligible),
                selection_row=selected)


def summarize(scored, idcol):
    rows = []
    for (cell, split, window, penalty, policy), total in scored.items():
        row = {idcol: cell, "split": split, "window_ms": window, "penalty": penalty, "policy": policy}
        row.update(total.columns())
        if penalty:
            reference = scored[cell, split, window, penalty, "T"]
            symmetric = scored[cell, split, window, penalty, "T_lambda"]
            row.update(deltas(total, reference))
            row.update({"vs_t_lambda_" + k: v for k, v in deltas(total, symmetric).items()})
        rows.append(row)
    return rows


def mark_tuned_frontiers(rows, idcol):
    groups = defaultdict(list)
    for i, row in enumerate(rows):
        if row["penalty"]:
            groups[row[idcol], row["split"], row["window_ms"]].append(i)
    for group in groups.values():
        for axis in COSTS:
            keep = set(frontier(group, lambda i: rows[i][axis], lambda i: rows[i]["met"]))
            for i in group:
                rows[i]["tuned_pareto_" + axis] = i in keep


def score_raw(paths, output, evaluation, eval_split, frozen_lambda=None):
    output.mkdir(parents=True, exist_ok=True)
    scored, parity_scores = {}, {}
    regional, regional_parity, regional_parity_t = defaultdict(Total), defaultdict(Total), defaultdict(Total)
    points, episodes, mechanism, oracle_pairs = [], [], [], []
    checks = defaultdict(int)
    cell_names = set()
    for path in paths:
        header, candidates, oracle, arms, verified = read_cell(path, evaluation, eval_split)
        cell = header["cell"]
        if cell in cell_names:
            raise ValueError(f"Duplicate cell {cell}")
        cell_names.add(cell)
        scores, parity, cell_points, cell_episodes, cell_mechanism, cell_oracles = build_cell(
            header, candidates, oracle, arms, verified, evaluation, eval_split)
        for key, total in scores.items():
            scored[cell, *key] = total
            for scope in scopes(header):
                regional[scope, *key].merge(total)
        for key, total in parity.items():
            parity_scores[cell, *key] = total
            for scope in scopes(header):
                regional_parity[scope, *key].merge(total)
                if key[2] != "baseline" and total.n:
                    regional_parity_t[scope, *key].merge(parity[key[0], key[1], "baseline", 0])
        for key, count in verified.items():
            checks[key] += count
        points.extend(cell_points)
        episodes.extend(cell_episodes)
        mechanism.extend(cell_mechanism)
        oracle_pairs.extend(cell_oracles)
        print(f"Scored {cell} with {len(candidates)} seed/branch/window rows", flush=True)
    parity_rows = []
    for totals, level in ((parity_scores, "cell"), (regional_parity, "scope")):
        for (where, split, window, mode, epsilon), total in totals.items():
            if mode != "baseline":
                baseline_full = totals[where, split, window, "baseline", 0]
                baseline = (baseline_full if level == "cell"
                            else regional_parity_t[where, split, window, mode, epsilon])
                parity_rows.append(dict(level=level, location=where, split=split, window_ms=window,
                                        mode=mode, epsilon=epsilon, requested_handovers=baseline_full.n,
                                        **(total.columns() if total.n else {"handovers": 0}),
                                        **(baseline.columns("t_") if baseline.n else {}),
                                        **(deltas(total, baseline) if total.n else {})))
    regional_rows = summarize(regional, "scope")
    cell_rows = summarize(scored, "cell")
    mark_tuned_frontiers(regional_rows, "scope")
    mark_tuned_frontiers(cell_rows, "cell")
    write_csv(output / "summary.csv", regional_rows)
    write_csv(output / "cell_scores.csv", cell_rows)
    write_csv(output / "parity.csv", parity_rows)
    write_csv(output / "frontier.csv", points)
    write_csv(output / "episode_scores.csv", episodes)
    write_csv(output / "mechanism.csv", mechanism)
    write_csv(output / "oracle_pairs.csv", oracle_pairs)
    freeze = freeze_from_train(regional_rows)
    if frozen_lambda is not None:
        frozen = fmt_lambda(frozen_lambda)
        write_csv(output / "frozen_choices.csv", [r for r in episodes if r["penalty"] == frozen
                                                 and r["policy"] in (METHOD, "T", "T_lambda")])
    with (output / "audit.json").open("w") as audit:
        json.dump(dict(cells=len(cell_names), training_seeds=TRAIN_SEEDS, evaluation_seeds=evaluation,
                       evaluation_split=eval_split, checks=dict(checks), freeze_from_train=freeze),
                  audit, indent=2)
        audit.write("\n")
    print(json.dumps(dict(checks), sort_keys=True), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raw", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--split", choices=("train", "pilot", "explore", "confirmation"), required=True)
    parser.add_argument("--seeds", nargs="+", type=int, help="Required for confirmation; pilot and explore default to the brief")
    parser.add_argument("--frozen-lambda", type=Decimal, choices=LAMBDAS,
                        help="Also emit the prespecified M2 and baseline choices.")
    args = parser.parse_args()
    defaults = {"train": (), "pilot": PILOT_SEEDS, "explore": EXPLORE_SEEDS}
    evaluation = tuple(args.seeds if args.seeds is not None else defaults.get(args.split, ()))
    if (set(evaluation) & set(TRAIN_SEEDS) or len(set(evaluation)) != len(evaluation)
            or (args.split == "confirmation" and not evaluation)
            or (args.split in defaults and not set(evaluation).issubset(defaults[args.split]))):
        parser.error("seed list does not match the requested split")
    if args.split == "confirmation" and args.frozen_lambda is None:
        parser.error("--frozen-lambda is required for confirmation")
    paths = sorted(args.raw.glob("*.jsonl.gz"))
    if not paths:
        parser.error("no raw files")
    score_raw(paths, args.output, evaluation, args.split, args.frozen_lambda)


if __name__ == "__main__":
    main()
