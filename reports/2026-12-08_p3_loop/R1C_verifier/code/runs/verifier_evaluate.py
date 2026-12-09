"""Conditional Stage 2 evaluator, one paired design/cell per invocation."""

import argparse
from functools import lru_cache
from pathlib import Path
from time import perf_counter
from dataclasses import replace

import numpy as np

from p3m.sim import Episode
from runs.verifier_premise import (TEST, TRAIN, WORKSPACE, build_base, manifest, prepare_seed,
                                   save_csv, design_key, scenario_actions)
from runs.verifier_summary import (DESIGN, action_order, collect, describe, fixed_action, read_rows,
                                   service, BOOTSTRAP_DRAWS, BOOTSTRAP_SEED)
from runs.verifiers import (V0_GRID, V1_GRID, V2_GRID, V3_GRID, V4_GRID, BoostedStumps, choose,
                            conformal_radius, features, observe, predict_replay, predict_rule)


def evaluate_path(stages, predict, fixed, *, radius=None):
    """A deferred decision is revisited at the selected epoch before it can commit."""
    epochs = sorted(stages)
    stage = epochs[0]
    durations = []
    while True:
        obs, options, stats = stages[stage]
        start = perf_counter()
        values = predict(obs, options, stats)
        fallback = fixed(options)
        chosen, issued = choose(values, fallback, radius=radius or 0, abstain=radius is not None)
        durations.append(1000 * (perf_counter() - start))
        if len(epochs) == 1 or int(chosen) == stage:
            return chosen, issued, durations
        stage = int(chosen)


def make_stages(model, control, actions, family, weight, *, mobility=False):
    traffic = model.traffic
    start = traffic.cutover
    if family == 'procedure':
        # Before G4 starts pre-hold, all four procedures have exactly the same history.
        first = start - actions['G4'].hold_slots
        return {0: (observe(control, first, weight), actions)}
    if traffic.generator == 'G4':
        raise ValueError('M10 timing/G4 can retrospectively hold frames before a recheck. '
                         'Use procedure/G4 with a declared lead or define an online edge buffer.')
    stages = {}
    for stage, arm in actions.items():
        epoch = int(stage)
        # Up through epoch, any still-feasible deferred arm has identical forwarding.
        prefix = replace(traffic, generator='none', cutover=arm.cutover,
                         forwarding_start=arm.forwarding_start, forwarding_slots=arm.forwarding_slots)
        no_commit = Episode.build(replace(model, traffic=prefix), control.seed, trace=control.trace)
        obs = observe(no_commit, arm.cutover, weight)
        if mobility:
            # Shadow no-change state replayed only through the same observed slot.
            obs = replace(obs, no_change=observe(control, arm.cutover, weight))
        stages[epoch] = (obs,
                         {action: candidate for action, candidate in actions.items() if int(action) >= epoch})
    return stages


def run_cell(args, key, seed_rows, job):
    cell = dict(zip((*DESIGN, 'window_ms', 'family', 'trigger', 'parameter_ms', 'receiver'), key, strict=True))
    if set(seed_rows['train']) != set(TRAIN) or set(seed_rows['test']) != set(TEST):
        raise ValueError('Verifier evaluation requires all ten train and ten exploration test seeds')
    tune = {seed: seed_rows['train'][seed] for seed in TRAIN[:5]}
    calibration = {seed: seed_rows['train'][seed] for seed in TRAIN[5:]}
    test = seed_rows['test']
    window = int(cell['window_ms'])
    family, trigger, parameter, receiver = (cell[k] for k in ('family', 'trigger', 'parameter_ms', 'receiver'))
    objective = 'loss_charged' if trigger == 'mobility' else 'loss'
    weight = float(next(iter(test[TEST[0]].values()))['weight'])
    base = build_base(job, cell['profile'], float(cell['speed_mps']))
    stages = {}
    history = args.history_ms
    for seed in (*TRAIN, *TEST):
        model, control, *_ = prepare_seed(base, job, seed)
        options = scenario_actions(model.traffic, args.premise_mode, job['variant'])[
            family, trigger, int(parameter), receiver]
        realized = make_stages(model, control, options, family, weight, mobility=trigger == 'mobility')
        stages[seed] = {stage: (obs, choices, {a: features(obs, t, window, history_ms=history)
                                              for a, t in choices.items()})
                        for stage, (obs, choices) in realized.items()}

    def fallback(options, train=tune):
        return fixed_action({seed: {a: values[a] for a in options} for seed, values in train.items()}, objective)

    # Error scores cover every eligible action simultaneously. The fixed arm does
    # not enter calibration, so fallback can use the strongest all-train choice.
    fixed = fallback(next(iter(test.values())), seed_rows['train'])
    default = '0' if family == 'timing' else 'G1'
    grid = {'V0': V0_GRID, 'V1': V1_GRID, 'V2': V2_GRID, 'V4': V4_GRID}
    stage_of = {seed: {id(v[0]): k for k, v in stages[seed].items()} for seed in stages}

    @lru_cache(maxsize=None)
    def replay(seed, stage, knob):
        obs, options, _ = stages[seed][stage]
        return predict_replay(obs, options, window, knob, reorder=receiver == 'in_order', history_ms=history)

    def train_v4(knob, seeds):
        examples = [(stats[a], int(tune[seed][a][objective])) for seed in seeds
                    for _, choices, stats in stages[seed].values() for a in choices]
        x, y = zip(*examples, strict=True)
        return BoostedStumps.fit(x, y, knob)

    def predictor(method, knob, seed, model=None, cached=False):
        if method == 'V4':
            return lambda obs, options, stats: {a: model.predict(features(obs, traffic, window, history_ms=history))
                                                for a, traffic in options.items()}
        if method in ('V0', 'V1'):
            return lambda obs, options, stats: predict_rule(obs, options, window, method, knob, history_ms=history)
        if cached:
            return lambda obs, options, stats: replay(seed, stage_of[seed][id(obs)], knob)
        return lambda obs, options, stats: predict_replay(obs, options, window, knob,
                                                         reorder=receiver == 'in_order', history_ms=history)

    tuning_rows = []
    winners = {}
    for method, knobs in grid.items():
        candidates = []
        for knob in knobs:
            total, total_service = 0, 0
            for seed, rows in tune.items():
                rest = {s: r for s, r in tune.items() if s != seed}
                fitted = train_v4(knob, rest) if method == 'V4' else None
                predict = predictor(method, knob, seed, fitted, cached=True)
                chosen, _, _ = evaluate_path(stages[seed], predict, lambda options: fallback(options, rest))
                total += int(rows[chosen][objective])
                total_service += service(rows[chosen])[0]
            candidates.append((total, -total_service, knob))
            tuning_rows.append(dict(**cell, method=method, knob=str(knob), tune_seeds=len(tune),
                                    loss=total, competitor_delivered=total_service))
        winners[method] = min(candidates)[2]
    residuals = [[abs(int(rows[a][objective]) - replay(seed, stage, winners['V2'])[a])
                  for stage, (_, choices, _) in stages[seed].items() for a in choices]
                 for seed, rows in calibration.items()]
    variants = [(method, knob, None) for method, knob in winners.items()]
    variants.extend(('V3', level, conformal_radius(residuals, level)) for level in V3_GRID)
    pairs = []
    model = train_v4(winners['V4'], tune)
    for method, knob, radius in variants:
        for seed, rows in sorted(test.items()):
            fit = winners['V2'] if method == 'V3' else knob
            predict = predictor(method, fit, seed, model)
            picked, approved, durations = evaluate_path(
                stages[seed], predict, lambda options: fallback(options, seed_rows['train']), radius=radius)
            outcomes = {a: int(row[objective]) for a, row in rows.items()}
            loss = outcomes[picked]
            fixed_loss = outcomes[fixed]
            hindsight = min(outcomes.values())
            delivered, offered = service(rows[picked])
            pairs.append(dict(**cell, objective=objective, seed=seed, method=method, knob=str(knob),
                              radius=radius, action=picked, default=default, fixed_action=fixed,
                              default_loss=outcomes[default], fixed_loss=fixed_loss, hindsight_loss=hindsight,
                              loss=loss, post_loss=int(rows[picked]['loss']),
                              protected_offered=int(rows[picked]['protected_offered']),
                              wait_offered=int(rows[picked]['waiting_offered']),
                              regret=loss - hindsight, gain=fixed_loss - loss, headroom=fixed_loss - hindsight,
                              approved=approved, **{f'unsafe_e{e}': approved and loss > e for e in (0, 1, 2)},
                              **{f'over_e{e}': loss > e for e in (0, 1, 2)},
                              competitor_delivered=delivered, competitor_offered=offered,
                              fixed_competitor_delivered=service(rows[fixed])[0], checks=len(durations),
                              decision_ms=sum(durations), max_check_ms=max(durations)))
    summary = []
    sample = np.random.default_rng(BOOTSTRAP_SEED).integers(len(test), size=(BOOTSTRAP_DRAWS, len(test)))
    v0 = {row['seed']: row for row in pairs if row['method'] == 'V0'}
    for method, knob, radius in variants:
        rows = [row for row in pairs if row['method'] == method and row['knob'] == str(knob)]
        avg_fixed = np.mean([row['fixed_loss'] for row in rows])
        avg_v0 = np.mean([v0[row['seed']]['loss'] for row in rows])
        avg_h = np.mean([row['headroom'] for row in rows])
        approvals = sum(row['approved'] for row in rows)
        total_checks = sum(row['checks'] for row in rows)
        total_offered = sum(row['competitor_offered'] for row in rows)
        total_wait = sum(row['wait_offered'] for row in rows) if trigger == 'mobility' else 0
        summary_row = dict(**cell, method=method, knob=str(knob), radius=radius, test_seeds=len(rows),
                           fixed_loss_mean=avg_fixed, v0_loss_mean=avg_v0, headroom_mean=avg_h,
                           coverage=approvals / len(rows), approvals=approvals,
                           **{f'unsafe_e{e}': sum(row[f'unsafe_e{e}'] for row in rows) for e in (0, 1, 2)},
                           **{f'over_e{e}': sum(row[f'over_e{e}'] for row in rows) for e in (0, 1, 2)},
                           competitor_delta_pp=100 * sum(row['competitor_delivered'] - row['fixed_competitor_delivered']
                                                         for row in rows) / total_offered if total_offered else None,
                           decision_ms=sum(row['decision_ms'] for row in rows) / total_checks,
                           max_check_ms=max(row['max_check_ms'] for row in rows),
                           loss_pp=100 * sum(row['loss'] for row in rows) / (
                               sum(row['protected_offered'] for row in rows) + total_wait))
        for metric in ('loss', 'regret', 'gain'):
            summary_row.update(describe([row[metric] for row in rows], sample, metric))
        summary_row.update(describe([v0[row['seed']]['loss'] - row['loss'] for row in rows], sample, 'gain_v0'))
        summary_row['relative_fixed'] = summary_row['gain_mean'] / avg_fixed if avg_fixed > 0 else None
        summary_row['relative_v0'] = summary_row['gain_v0_mean'] / avg_v0 if avg_v0 > 0 else None
        summary_row['headroom_captured'] = summary_row['gain_mean'] / avg_h if avg_h > 0 else None
        summary.append(summary_row)
    frontier = []
    for action in next(iter(test.values())):
        picks = [rows[action] for rows in test.values()]
        frontier.append(dict(**cell, arm=f'fixed-{action}', knob='',
                             mean_loss=np.mean([int(row[objective]) for row in picks]),
                             rival=sum(service(row)[0] for row in picks),
                             rival_offered=sum(service(row)[1] for row in picks)))
    for method, knob, _ in variants:
        picks = [row for row in pairs if row['method'] == method and row['knob'] == str(knob)]
        frontier.append(dict(**cell, arm=method, knob=str(knob), mean_loss=np.mean([row['loss'] for row in picks]),
                             rival=sum(row['competitor_delivered'] for row in picks),
                             rival_offered=sum(row['competitor_offered'] for row in picks)))
    for row in frontier:
        row['pareto'] = not any(other['mean_loss'] <= row['mean_loss'] and other['rival'] >= row['rival']
                                and (other['mean_loss'], other['rival']) != (row['mean_loss'], row['rival'])
                                for other in frontier)
    return pairs, summary, tuning_rows, frontier


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('premise_csv', type=Path)
    parser.add_argument('--premise-mode', required=True,
                        choices=('core', 'reduced', 'stress', 'deadline', 'local', 'full'))
    parser.add_argument('--family', choices=('timing', 'procedure'), required=True)
    parser.add_argument('--trigger', choices=('maintenance', 'mobility', 'immediate'), required=True)
    parser.add_argument('--parameter', type=int, required=True)
    parser.add_argument('--window', type=int, choices=(100, 200), required=True)
    parser.add_argument('--receiver', choices=('unordered', 'in_order'), default='unordered')
    parser.add_argument('--history-ms', type=int, choices=(10, 40), default=40)
    parser.add_argument('--manifest', type=Path, default=WORKSPACE / 'M10_v23/screen/production_manifest_6.jsonl')
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    subset = [row for row in read_rows([args.premise_csv]) if tuple(row[k] for k in (
        'window_ms', 'family', 'trigger', 'parameter_ms', 'receiver')) == (
            str(args.window), args.family, args.trigger, str(args.parameter), args.receiver)]
    cells = collect(subset)
    if len(cells) != 1:
        parser.error('One existing design and one cell per invocation')
    key, seeds = next(iter(cells.items()))
    jobs = manifest(args.manifest)
    job = next(job for job in jobs.values() if tuple(map(str, design_key(job))) == key[:5])
    results = run_cell(args, key, seeds, job)
    args.out.mkdir(parents=True, exist_ok=False)
    for name, rows in zip(('pairs.csv', 'summary.csv', 'tuning.csv', 'frontier.csv'), results, strict=True):
        save_csv(args.out / name, rows)


if __name__ == '__main__':
    main()
