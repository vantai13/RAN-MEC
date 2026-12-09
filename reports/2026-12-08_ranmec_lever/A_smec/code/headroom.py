"""Replay two separately measured conditions on a nominal frame clock."""
from collections import defaultdict, deque
from itertools import combinations

import numpy as np

from measurements import FPS, SETTINGS, SLO

POLICIES = ("less_loaded", "always_other", "uniform_random_expected", "round_robin",
            *(f"ewma_{k}" for k in SETTINGS["ewma_history"]))


def completion_history(delays, fps, frame_ids):
    arrivals_us = frame_ids * 1_000_000 / fps
    schedules = []
    for delay in delays.T:
        finite = np.isfinite(delay)
        schedules.append(sorted(zip(arrivals_us[finite] + delay[finite] * 1000, delay[finite])))
    return arrivals_us, schedules


def ewma_choices(delays, fps, frame_ids):
    """Use replies strictly before each decision. Both servers have shadow telemetry."""
    arrivals, schedules = completion_history(delays, fps, frame_ids)
    lengths = SETTINGS["ewma_history"]
    histories = [deque(maxlen=max(lengths)) for _ in schedules]
    cursors = [0 for _ in schedules]
    choices = np.zeros((len(arrivals), len(lengths)), dtype=int)
    weights = {length: (1 - 2/(length+1)) ** np.arange(length) for length in lengths}
    for i, arrival in enumerate(arrivals):
        updated = False
        for server, schedule in enumerate(schedules):
            while cursors[server] < len(schedule) and schedule[cursors[server]][0] < arrival:
                histories[server].appendleft(schedule[cursors[server]][1])
                cursors[server] += 1
                updated = True
        if i:
            choices[i] = choices[i-1]
        if updated:
            for j, length in enumerate(lengths):
                estimates = []
                for history in histories:
                    values = list(history)[:length]
                    w = weights[length][:len(values)]
                    estimates.append(float(np.dot(values, w)/sum(w)) if values else np.inf)
                choices[i, j] = int(estimates[1] < estimates[0])
    return choices


def replay(first, second, fps, slo):
    if not first or not second:
        return None
    left = max(min(first), min(second))
    right = min(max(first), max(second))
    if right < left:
        return None
    ids = np.arange(left, right+1)
    delays = np.array([[arm.get(i, np.inf) for arm in (first, second)] for i in ids])
    met = delays <= slo
    ewma = ewma_choices(delays, fps, ids)
    policies = np.column_stack((
        met[:, 0], met[:, 1], met.mean(axis=1), met[np.arange(len(ids)), np.arange(len(ids)) % 2],
        met[np.arange(len(ids))[:, None], ewma],
    ))
    oracle = met.any(axis=1)
    assert np.all(policies <= oracle[:, None])
    return ids, policies, oracle, np.isfinite(delays)


def windows_for(seconds, fps, ids, policies, oracle, finite, only_observed=False):
    windows = (ids - 1) // (seconds * fps)
    eligible = finite.all(axis=1) if only_observed else np.ones(len(ids), dtype=bool)
    additions = []
    for start, stop in zip(np.r_[0, np.flatnonzero(np.diff(windows)) + 1],
                           np.r_[np.flatnonzero(np.diff(windows)) + 1, len(ids)]):
        mask = eligible[start:stop]
        if not mask.any():
            continue
        totals = policies[start:stop][mask].sum(axis=0)
        ceiling = int(oracle[start:stop][mask].sum())
        best_arm = max(totals[:2])
        assert ceiling >= best_arm
        additions.append(np.r_[mask.sum(), totals, ceiling, best_arm])
    return additions


def aggregate(matrix):
    den = matrix[..., 0]
    baseline = matrix[..., 1:-2]/den[..., None]
    paired = matrix[..., -2]/den
    by_window = matrix[..., -1]/den
    iid = 1 - (1-baseline[..., 0]) * (1-baseline[..., 1])
    return baseline, np.stack((iid, paired, by_window), axis=-1)


def make_rows(meta, by_run, seed):
    all_windows = np.concatenate(by_run)
    total = all_windows.sum(axis=0)
    base, oracles = aggregate(total)
    assert oracles[1] >= oracles[2] >= max(base[:2])
    assert oracles[0] >= max(base[:2])-1e-12
    rng = np.random.default_rng(seed)
    n_windows = len(all_windows)
    replicates = SETTINGS["bootstrap_replicates"]
    window_totals = np.empty((replicates, len(total)))
    for start in range(0, replicates, 100):
        batch = min(100, replicates-start)
        sample = rng.integers(n_windows, size=(batch, n_windows))
        window_totals[start:start+batch] = all_windows[sample].sum(axis=1)
    run_totals = np.asarray([run.sum(axis=0) for run in by_run])
    run_sample = rng.integers(len(by_run), size=(replicates, len(by_run)))
    for totals in (window_totals, run_totals[run_sample].sum(axis=1)):
        assert np.all(totals[:, 0] > 0)
    base_window, oracle_window = aggregate(window_totals)
    base_run, oracle_run = aggregate(run_totals[run_sample].sum(axis=1))
    best = int(np.argmax(base))
    gap = 100 * (oracles - base[best])
    interval = np.percentile(100*(oracle_window - base_window.max(axis=1)[:, None]), [2.5, 97.5], axis=0)
    run_interval = np.percentile(100*(oracle_run - base_run.max(axis=1)[:, None]), [2.5, 97.5], axis=0)
    rows = []
    for index, name in enumerate(("per_request_independent_draws", "per_request_frame_aligned",
                                 "per_window_frame_aligned")):
        rows.append(dict(
            **meta, oracle=name, paired_runs=len(by_run), windows=n_windows, n=int(total[0]),
            **{f"{name}_met_n": float(total[j+1]) for j, name in enumerate(POLICIES)},
            **{f"{name}_pct": 100*value for name, value in zip(POLICIES, base)},
            oracle_met_n=round(float(oracles[index]*total[0]), 8),
            oracle_met_pct=100*oracles[index], best_simple=POLICIES[best], best_simple_pct=100*base[best],
            oracle_minus_best_pp=float(gap[index]),
            window_bootstrap_lo_pp=interval[0, index], window_bootstrap_hi_pp=interval[1, index],
            run_bootstrap_lo_pp=run_interval[0, index] if len(by_run) > 1 else None,
            run_bootstrap_hi_pp=run_interval[1, index] if len(by_run) > 1 else None,
            screening_point_result="KEEP" if gap[index] >= SETTINGS["kill_threshold_pp"] else "KILL",
        ))
    return rows


def condition_order(condition):
    return 0 if condition == "nostress" else (
        100 if condition == "busy" else int(condition.rsplit("-", 1)[1]))


def score_headroom(conditions, required_arm=None):
    groups = defaultdict(list)
    for key in conditions:
        study, app, city, label = key
        groups[study, app, city].append(label)
    output = []
    pairing = []
    for (study, app, city), labels in sorted(groups.items()):
        for first, second in combinations(sorted(labels, key=condition_order), 2):
            if required_arm is not None and required_arm not in (first, second):
                continue
            first_logs = conditions[study, app, city, first].frames
            second_logs = conditions[study, app, city, second].frames
            fps = FPS[app]
            trials = []
            for left_name, right_name in zip(first_logs, second_logs):
                scored = replay(first_logs[left_name], second_logs[right_name], fps, SLO[app])
                if scored is None:
                    continue
                ids, _, _, finite = scored
                trials.append(scored)
                pairing.append(dict(
                    study=study, app=app, city=city, arm_a=first, arm_b=second,
                    run_a=left_name, run_b=right_name, first_id=ids[0], last_id=ids[-1],
                    n_overlap=len(ids), both_observed_n=int(finite.all(axis=1).sum()),
                    a_missing_n=int((~finite[:, 0]).sum()), b_missing_n=int((~finite[:, 1]).sum()),
                    unused_a_runs=max(0, len(first_logs)-len(second_logs)),
                    unused_b_runs=max(0, len(second_logs)-len(first_logs)),
                ))
            for seconds in SETTINGS["bootstrap_window_seconds"]:
                for mode in ("span_missing_miss", "both_observed_only"):
                    by_run = [np.asarray(windows_for(seconds, fps, *trial,
                                                    only_observed=mode == "both_observed_only"))
                              for trial in trials]
                    by_run = [run for run in by_run if len(run)]
                    if by_run:
                        meta = dict(study=study, app=app, city=city, arm_a=first, arm_b=second,
                                    sample=mode, reconstructed_fps=fps, window_s=seconds)
                        output.extend(make_rows(meta, by_run, SETTINGS["bootstrap_seed"]))
    return output, pairing
