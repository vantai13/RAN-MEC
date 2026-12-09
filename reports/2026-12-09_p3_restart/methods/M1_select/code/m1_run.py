"""Score M1 on saved paired ladder outcomes and write reproducibility tables."""
import argparse
from collections import Counter, defaultdict
import csv
from pathlib import Path

import numpy as np
from scipy.stats import t as student_t

from m1_data import (ARM, BRANCHES, COPY, ELIGIBLE, EXPLORE, FEATURES, LABEL, MAIN_OPTIONS, MENU,
                     ORACLE, PAIRS, PILOT, PUB, RADIO, TRAIN, W200, WINDOWS,
                     add_data_arguments, cell_names, load, protected_and_rival)
from m1_selectors import (FAMILIES, TRANSFER, best_pair, fitted_pick, rank, source_summaries,
                          static, transfer_choices, tune_local, weights)


def variant_name(v):
    col = v.features[0] if len(v.features) == 1 else "full" if v.features == FEATURES else "small"
    return f"{v.name}:{col}:{v.parameter}"


def groups(cell):
    result = ["all", cell.region]
    if cell.region != "sourced_profiles":
        result.append("sensitivity_all")
    return result


def radio_name(pair):
    return "/".join(map(str, pair))


def write_csv(path, rows, headers=None):
    if not rows and headers is None:
        return
    with path.open("w", newline="") as out:
        writer = csv.DictWriter(out, fieldnames=headers or tuple(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def method_row(cell, ep, protocol, method, window, branch, index):
    w, b = WINDOWS.index(window), BRANCHES.index(branch)
    if method in ORACLE:
        if method not in ep.oracle:
            return None
        r = ep.oracle[method][w, b]
        choice, pair = r["choice"], None
        met, rival, offered = (r[f] for f in ("met", "rival_met", "offered"))
        block, mb, freeze = (r[f] for f in ("blocking_ms", "inter_edge_mb", "service_freeze_ms"))
        upper, exact = r["oracle_upper_bound"], r["oracle_exact"]
    else:
        choice, pair = LABEL[index], RADIO[index]
        met, rival, offered = (int(x) for x in ep.points[w, b, index])
        block, mb, freeze = (float(x) for x in ep.costs[w, b, index])
        block = block if np.isfinite(block) else None
        # Evaluate within the exact extended domain. O_copy covers its own domain.
        for name, valid in (("O", True), ("O_copy", index in COPY)):
            if name in ep.oracle and valid:
                r = ep.oracle[name][w, b]
                if not met <= r["met"] <= r["oracle_upper_bound"]:
                    raise AssertionError((cell.name, ep.seed, window, branch, method, name))
        upper, exact = "", ""
    return dict(protocol=protocol, cell=cell.name, region=cell.region, split=ep.split,
                seed=ep.seed, window_ms=window, branch=branch, branch_weight=cell.weights[b] / 1000,
                method=method, choice=choice, radio=radio_name(pair) if pair is not None else "",
                decision_slot=ep.decision_slots[pair] if pair is not None else "",
                met=met, offered=offered, rival_met=rival, blocking_ms=block,
                inter_edge_mb=mb, service_freeze_ms=freeze, oracle_upper=upper, oracle_exact=exact)


def add_choices(rows, cell, ep, protocol, window, choices):
    for method, index in choices.items():
        for branch in BRANCHES:
            row = method_row(cell, ep, protocol, method, window, branch, index)
            if row is not None:
                rows.append(row)


def record_winner(winners, cell, ep, window, name, combo, truth, index, t):
    tied = combo[truth[combo, 0] == truth[index, 0]]
    ties = tied[truth[tied, 1] == truth[index, 1]]
    winners.append(dict(cell=cell.name, region=cell.region, split=ep.split, seed=ep.seed,
                        window_ms=window, premise=name, radio=radio_name(RADIO[index]),
                        menu=len(combo), choice=LABEL[index], arm=ARM[index], tied_frames=len(tied),
                        tied_rival=len(ties), tied_arms="|".join(dict.fromkeys(ARM[i] for i in tied)),
                        gain_over_T=(truth[index, 0] - truth[t, 0]) / 1000))


def tally(rows, cells):
    buckets = defaultdict(list)
    episode_pairs = defaultdict(list)
    for row in rows:
        prefix = tuple(row[k] for k in ("protocol", "split", "window_ms"))
        for scope, name in (("cell", row["cell"]), *(("region", g) for g in groups(cells[row["cell"]]))):
            keys = (*prefix, scope, name)
            buckets[(*keys, row["method"], row["branch"])].append((row, 1.0))
            buckets[(*keys, row["method"], "weighted")].append((row, row["branch_weight"]))
        episode_pairs[(*prefix, row["cell"], row["seed"], row["method"])].append(row)
    fields = ("protocol", "split", "window_ms", "scope", "group", "method", "branch")
    scores = []
    score_buckets = {}
    for key, observations in sorted(buckets.items()):
        episodes = sum(w for _, w in observations)
        blocks = [(r["blocking_ms"], w) for r, w in observations if r["blocking_ms"] is not None]
        migrating = sum(w for _, w in blocks)
        frames = sum(w * r["met"] for r, w in observations)
        offered = sum(w * r["offered"] for r, w in observations)
        rival = sum(w * r["rival_met"] for r, w in observations)
        block = sum(w * val for val, w in blocks)
        mb = sum(w * r["inter_edge_mb"] for r, w in observations)
        freeze = sum(w * r["service_freeze_ms"] for r, w in observations)
        has_oracle = observations[0][0]["oracle_upper"] != ""
        upper = sum(w * r["oracle_upper"] for r, w in observations) if has_oracle else None
        inexact = sum(not r["oracle_exact"] for r, _ in observations) if has_oracle else None
        score = dict(zip(fields, key, strict=True), handovers=round(episodes, 8), offered=round(offered, 6),
                     frames=round(frames, 6), frames_per_ho=frames / episodes,
                     rival_frames_per_ho=rival / episodes, inter_edge_mb_per_ho=mb / episodes,
                     blocking_ms_per_ho=block / episodes, migration_mass_ho=round(migrating, 6),
                     blocking_ms_per_migrating_ho=block / migrating if migrating else None,
                     service_freeze_ms_per_ho=freeze / episodes,
                     oracle_upper_frames=upper, oracle_inexact_branch_rows=inexact)
        scores.append(score)
        score_buckets[key] = score
    deltas = []
    episode_deltas = defaultdict(list)
    seed_deltas = defaultdict(lambda: defaultdict(list))
    for (protocol, split, window, name, seed, method), pair in episode_pairs.items():
        if method in ("T", *ORACLE):
            continue
        base = {row["branch"]: row for row in episode_pairs[protocol, split, window, name, seed, "T"]}
        oracle = {row["branch"]: row for row in episode_pairs.get(
            (protocol, split, window, name, seed, "O"), ())}
        change = {}
        gaps = {}
        for row in pair:
            branch = row["branch"]
            change[branch] = row["met"] - base[branch]["met"]
            if oracle:
                gaps[branch] = oracle[branch]["met"] - row["met"]
        change["weighted"] = sum(r["branch_weight"] * change[r["branch"]] for r in pair)
        if oracle:
            gaps["weighted"] = sum(r["branch_weight"] * gaps[r["branch"]] for r in pair)
        for branch, delta in change.items():
            for scope, group in (("cell", name), *(("region", g) for g in groups(cells[name]))):
                aggregate = (protocol, split, window, scope, group, method, branch)
                episode_deltas[aggregate].append((delta, gaps.get(branch)))
                if split == "explore":
                    seed_deltas[aggregate][seed].append(delta)
    for key, values in sorted(episode_deltas.items()):
        if key not in score_buckets:
            raise AssertionError(key)
        n = len(values)
        d = [p[0] for p in values]
        gaps = [p[1] for p in values if p[1] is not None]
        seed_block = seed_deltas.get(key, {})
        cells_per_seed = {len(values) for values in seed_block.values()}
        seed_ci = None
        if len(seed_block) >= 10 and len(cells_per_seed) == 1:
            by_seed = np.array([np.mean(values) for values in seed_block.values()])
            se = by_seed.std(ddof=1) / np.sqrt(len(by_seed))
            seed_ci = float(student_t.ppf(.975, len(by_seed) - 1) * se)
        deltas.append(dict(zip(fields, key, strict=True), handovers=n, delta_T_frames=round(sum(d), 6),
                           delta_T_per_ho=sum(d) / n,
                           wins=sum(v > 1e-9 for v in d), ties=sum(abs(v) <= 1e-9 for v in d),
                           losses=sum(v < -1e-9 for v in d), oracle_handovers=len(gaps),
                           gap_O_frames=round(sum(gaps), 6) if gaps else None,
                           gap_O_per_ho=sum(gaps) / len(gaps) if gaps else None,
                           explore_seed_blocks=len(seed_block) if seed_block else None,
                           delta_T_ci95_low=sum(d) / n - seed_ci if seed_ci is not None else None,
                           delta_T_ci95_high=sum(d) / n + seed_ci if seed_ci is not None else None))
    return scores, deltas


def menu_counts(cells):
    for cell in cells.values():
        for pair in PAIRS:
            logged = [i for i, r in enumerate(RADIO) if r == pair]
            yield dict(cell=cell.name, region=cell.region, radio=radio_name(pair),
                       ranked_configurations=len(logged), published_configurations=len(set(logged) & set(PUB)),
                       fixed_radio_configurations=len(MENU[pair]),
                       mechanisms="|".join(f"{a}:{n}" for a, n in Counter(ARM[i] for i in MENU[pair]).items()),
                       excluded="|".join(LABEL[i] for i in logged if i not in ELIGIBLE))


def aggregate_winners(rows, cells):
    counts = Counter()
    totals = Counter()
    for r in rows:
        for scope, group in (("cell", r["cell"]), *(("region", g) for g in groups(cells[r["cell"]]))):
            key = (scope, group, r["split"], r["window_ms"], r["premise"])
            totals[key] += 1
            counts[key + (r["arm"],)] += 1
    for (scope, group, split, window, premise, arm), n in sorted(counts.items()):
        denom = totals[scope, group, split, window, premise]
        yield dict(scope=scope, group=group, split=split, window_ms=window, premise=premise,
                   arm=arm, wins=n, handovers=denom)


def measure_signal(cell, ep, t, fitting, choices, truth, r):
    """An independent consequence of timely migration: relative radio favors L4 over L0."""
    l0 = next(i for i in MENU[r] if ARM[i] == "L0")
    l4 = next(i for i in MENU[r] if ARM[i] == "L4")
    predictor = "target_minus_serving_sinr_db"
    levels = [cell.episodes[s].features[r][predictor] for s in fitting]
    median = np.median([x for x in levels if x is not None]) if any(
        x is not None for x in levels) else None
    q = ep.features[r][predictor]
    return dict(cell=cell.name, region=cell.region, split=ep.split, seed=ep.seed,
                radio=radio_name(r), decision_slot=ep.decision_slots[r], **ep.features[r],
                realized_lead_audit_ms=ep.realized_lead[r], eventual_rlf_audit=ep.rlf[r],
                target_sinr_group="high" if q is not None and median is not None and q > median
                else "low" if q is not None and median is not None else "missing",
                l4_minus_l0_frames=(truth[l4, 0] - truth[l0, 0]) / 1000,
                t=LABEL[t], s=LABEL[choices["S_r"]], e=LABEL[choices["E_r"]],
                e_minus_s=(truth[choices["E_r"], 0] - truth[choices["S_r"], 0]) / 1000,
                **{f"{name}_gain": (truth[choices[name], 0] - truth[t, 0]) / 1000 for name in FAMILIES if name in choices})


def evaluate(cells, requested, frozen, only_frozen=False):
    rows, winners, tuning, variants, signal, transfers = [], [], [], [], [], []
    global_t = {}
    local_families = (FAMILIES if not only_frozen else
                      {frozen: FAMILIES[frozen]} if frozen in FAMILIES else {})
    use_transfer = not only_frozen or frozen in TRANSFER
    source_cache = {}
    for cell in cells.values():
        candidates = tuple(cell.episodes) if requested is None else tuple(requested)
        full_train = None
        hypothetical = defaultdict(list)
        distances = {name: cell.distance(other) for name, other in cells.items() if name != cell.name}
        for seed in sorted(candidates):
            ep = cell.episodes[seed]
            fitting = tuple(s for s in TRAIN if s != seed)
            if seed in TRAIN or full_train is None:
                y = weights(cell, fitting)
                t = static(y)
                r = RADIO[t]
                r_best = best_pair(y)
                r_static = RADIO[static(y, ELIGIBLE)]
                hyper, inner = tune_local(cell, fitting, local_families) if local_families else ({}, {})
                fit = (y, t, r, r_best, r_static, hyper, inner)
                if seed not in TRAIN:
                    full_train = fit
                for name, vals in inner.items():
                    tuning.append(dict(cell=cell.name, fit="full" if seed not in TRAIN else str(seed),
                                       radio=radio_name(r), reference=LABEL[t], config=variant_name(name),
                                       train_cv_ho=len(fitting), frame_sum=vals[0] / 1000,
                                       rival_frame_sum=vals[1] / 1000, selected=hyper[name.name] == name))
            else:
                fit = full_train
            y, t, r, r_best, r_static, hyper, _ = fit
            global_t[cell.name, seed] = t
            picks = {name: fitted_pick(cell, fitting, seed, v, t) for name, v in hyper.items()}
            alternatives = {v: fitted_pick(cell, fitting, seed, v, t) for vs in local_families.values() for v in vs}
            truth = protected_and_rival(cell, ep)
            for v, a in alternatives.items():
                variants.append(dict(cell=cell.name, region=cell.region, split=ep.split, seed=seed,
                                     config=variant_name(v), choice=LABEL[a], T=LABEL[t],
                                     frames=truth[a, 0] / 1000, T_frames=truth[t, 0] / 1000,
                                     delta_T=(truth[a, 0] - truth[t, 0]) / 1000))
            for w, window in enumerate(WINDOWS):
                target = protected_and_rival(cell, ep, w)
                choices = {"T": t, "S_r": static(y, MENU[r]), "S_best": static(y, MENU[r_best]),
                           "S_static_pair": static(y, MENU[r_static]), **picks}
                for name, pair in (("E_r", r), ("E_best", r_best), ("E_static_pair", r_static)):
                    combo = MENU[pair]
                    choices[name] = rank(target, combo)
                    record_winner(winners, cell, ep, window, name, combo, target, choices[name], t)
                if any(RADIO[a] != r or target[a, 0] > target[choices["E_r"], 0] for a in picks.values()):
                    raise AssertionError("Local selector violated its fixed-radio hindsight ceiling")
                if w == W200:
                    signal.append(measure_signal(cell, ep, t, fitting, choices, target, r))
                if frozen in picks:
                    choices["M1_frozen"] = picks[frozen]
                choices.update(dict.fromkeys(ORACLE))
                add_choices(rows, cell, ep, "within", window, choices)
                for tag, pair in (("S_r_hindsight", r), ("S_best_hindsight", r_best)):
                    hypothetical[ep.split, window, tag, pair].append(ep)
            if not use_transfer or len(cells) < 2:
                continue
            held_seed = seed if seed in TRAIN else None
            if held_seed not in source_cache:
                source_cache[held_seed] = source_summaries(cells, held_seed)
            tr_seeds, summaries = source_cache[held_seed]
            for protocol, sources in (
                ("LOCO", {n: c for n, c in cells.items() if n != cell.name}),
                ("LORO", {n: c for n, c in cells.items() if c.region != cell.region}),
            ):
                if not sources:
                    continue
                chosen, close, matched, references = transfer_choices(
                    cell, seed, sources, tr_seeds, summaries, distances)
                if any(RADIO[chosen[m]] != RADIO[references[m]] for m in TRANSFER):
                    raise AssertionError("Transfer model changed its fixed radio")
                if only_frozen:
                    chosen = {m: chosen[m] for m in ("global", "nearest", frozen)}
                if frozen in chosen:
                    chosen["M1_frozen"] = chosen[frozen]
                transfers.append(dict(cell=cell.name, region=cell.region, protocol=protocol, split=ep.split,
                                      seed=seed, source_cells=len(sources), source_train_seeds=len(tr_seeds),
                                      nearest_cell=close[0], nearest_distance=distances[close[0]],
                                      nearest_three="|".join(close), matched_cells="|".join(matched),
                                      transfer_radio=radio_name(RADIO[references["transfer_static"]]),
                                      matched_radio=radio_name(RADIO[references["transfer_matched"]]),
                                      consensus_radio=radio_name(RADIO[references["transfer_consensus"]])))
                for w, window in enumerate(WINDOWS):
                    add_choices(rows, cell, ep, protocol, window, {"T": t, **chosen, **dict.fromkeys(ORACLE)})
        for (_, window, tag, pair), episodes in hypothetical.items():
            w = WINDOWS.index(window)
            fit_y = np.array([protected_and_rival(cell, ep, w) for ep in episodes])
            chosen = static(fit_y, MENU[pair])
            for ep in episodes:
                add_choices(rows, cell, ep, "within", window, {tag: chosen})
    return rows, winners, tuning, variants, signal, transfers, global_t


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    add_data_arguments(parser)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--evaluation-seeds", type=int, nargs="+", help="explicit evaluated seeds")
    parser.add_argument("--future-confirmation", action="store_true",
                        help="operator-authorized future run on explicit non-development seeds")
    parser.add_argument("--frozen-method", choices=(*FAMILIES, *TRANSFER),
                        help="label one fixed family as M1_frozen using train-only fitting")
    args = parser.parse_args()
    requested = args.evaluation_seeds
    if requested and len(set(requested)) != len(requested):
        parser.error("duplicate evaluation seeds")
    if args.future_confirmation and (not requested or not args.frozen_method or any(
            s in (*TRAIN, *PILOT, *EXPLORE) or not 98000 <= s < 98040 for s in requested)):
        parser.error("future confirmation needs a frozen method and explicit confirmation seeds")
    if not args.future_confirmation and requested and set(requested) - set((*TRAIN, *PILOT, *EXPLORE)):
        parser.error("requested seeds are outside the M1 development allowlist")
    cells = load(args.raw_dir, cell_names(args.cells), requested, args.future_confirmation)
    rows, winners, tuning, variants, signal, transfers, choices = evaluate(cells, requested, args.frozen_method, args.future_confirmation)
    scores, deltas = tally(rows, cells)
    args.output.mkdir(parents=True, exist_ok=True)
    for name, table in (
        ("episodes", rows), ("scores", scores), ("differences", deltas),
        ("menu_counts", list(menu_counts(cells))), ("e_winners", winners),
        ("e_winner_counts", list(aggregate_winners(winners, cells))), ("hyperparameters", tuning),
        ("variants", variants), ("mechanism", signal), ("transfer_sources", transfers),
    ):
        write_csv(args.output / f"{name}.csv", table)
    counts = Counter(cells[c].episodes[s].split for c, s in choices)
    print(f"Checked {len(cells)} cells and {len(choices)} HO; split counts: {dict(counts)}")
    print(f"Scored {len(rows)} branch-window choices. Output: {args.output}")


if __name__ == "__main__":
    main()
