"""Timing pilot and checkpointed D3 sweep."""
import argparse
import csv
import ctypes
import json
import math
import multiprocessing
import resource
import time
from concurrent.futures import ProcessPoolExecutor
from dataclasses import asdict
from functools import cache
from pathlib import Path

import numpy as np

from design import (
    ARMS, ROOT, SEEDS, configurations, load_traces, model, pilot_candidates,
    sample_designs, write_designs,
)

STAGES = (80, 160, 320, 640)
BOOT = 600
SESSION_FIELDS = [
    "offered", "met", "complete", "lost_ul", "lost_dl", "censored",
    "lat_sum_us", "lat_p95_us", "lat_p99_us", "tail_excess_us",
    *[f"largest_{c}" for c in ("ul", "rtt", "gpu_q", "gpu_s", "dl")],
    *[f"removable_{c}" for c in ("ul", "rtt", "gpu_q", "gpu_s", "dl")],
    *[f"component_sum_{c}_us" for c in ("ul", "rtt", "gpu_q", "gpu_s", "dl")],
    "ul_bytes", "dl_bytes",
]
MATRIX = np.ctypeslib.ndpointer(dtype=np.int32, flags="C_CONTIGUOUS")
FLOATS = np.ctypeslib.ndpointer(dtype=np.float64, flags="C_CONTIGUOUS")


@cache
def library():
    lib = ctypes.CDLL(str(ROOT / "slot.so"))
    lib.session.argtypes = [MATRIX, MATRIX, MATRIX, FLOATS, MATRIX, ctypes.c_int,
                            ctypes.c_uint64, MATRIX]
    lib.session.restype = ctypes.c_int
    lib.session_with_window.argtypes = [*lib.session.argtypes, ctypes.c_int]
    lib.session_with_window.restype = ctypes.c_int
    lib.replay.argtypes = [MATRIX, MATRIX, MATRIX, ctypes.c_int, MATRIX, MATRIX, MATRIX, MATRIX]
    lib.replay.restype = None
    return lib


@cache
def traces():
    return load_traces(ROOT / "inputs" / "smec_samples.csv")


def run_session(inputs, seed, release_seconds=4):
    cfg, groups, caps, local, stress = inputs
    services = traces()[stress]
    out = np.zeros((release_seconds * int(cfg[7]) + 4, 9), dtype=np.int32)
    n = library().session_with_window(
        cfg, groups, caps, local, services, services.shape[1], seed, out, release_seconds
    )
    if not 0 < n <= out.shape[0]:
        raise ValueError(f"Invalid native frame count: {n}")
    return out[:n]


def session_metrics(frames, deadline):
    status, latency = frames[:, :2].T
    completed = status == 1
    pieces = frames[completed, 2:7]
    delays = latency[completed]
    if np.any(pieces < 0) or np.any(pieces.sum(axis=1) != delays):
        raise ValueError("Invalid clock accounting")
    missed = delays > deadline
    largest = np.bincount(np.argmax(pieces[missed], axis=1), minlength=5)
    removable = ((delays[missed, None] - pieces[missed]) <= deadline).sum(axis=0)
    if len(delays):
        p95, p99 = np.quantile(delays, [.95, .99], method="inverted_cdf")
        excess = p99 - np.quantile(pieces, .99, axis=0, method="inverted_cdf").sum()
    else:
        p95 = p99 = excess = np.nan
    return np.asarray([len(frames), (~missed).sum(), completed.sum(), (status == 2).sum(),
                       (status == 3).sum(), (status == 0).sum(), delays.sum(), p95, p99, excess,
                       *largest, *removable, *pieces.sum(axis=0), *frames[:, -2:].sum(axis=0)])


@cache
def bootstrap_weights(n):
    return np.random.default_rng(np.random.SeedSequence([917023, n])).multinomial(
        n, np.full(n, 1 / n), size=BOOT).astype(float)


def miss_ci(sessions):
    n = len(sessions)
    offered = sessions[:, :, 0]
    met = sessions[:, :, 1]
    miss = offered - met
    p = miss.sum(axis=0) / offered.sum(axis=0)
    weights = bootstrap_weights(n)
    boot = (weights @ miss) / (weights @ offered)
    l, h = np.quantile(boot, [.025, .975], axis=0)
    # Session-cluster guard for unseen tails and for discrete, nearly constant data.
    var_mean = np.var(miss - offered * p, axis=0, ddof=1) / n / offered.mean(axis=0)**2
    eff = np.divide(p * (1 - p), var_mean, out=offered.sum(axis=0).astype(float), where=var_mean > 0)
    eff = np.clip(eff, n, offered.sum(axis=0))
    eff[(p == 0) | (p == 1)] = n
    z2 = 1.959964**2
    den = 1 + z2 / eff
    center = (p + z2 / (2 * eff)) / den
    radius = np.sqrt(z2 * (p * (1 - p) / eff + z2 / (4 * eff**2))) / den
    return p, np.minimum(l, np.maximum(0, center - radius)), np.maximum(h, np.minimum(1, center + radius))


def summaries(frames, deadline):
    status, latency = frames[:, :2].T
    complete = status == 1
    finite = latency[complete] / 1000
    terminal_loss = (status == 2) | (status == 3)
    censor = status == 0
    if np.any(latency[censor] <= deadline):
        raise ValueError("Censored frame with unresolved deadline")
    c95 = c99 = cmean = excess = np.nan
    if finite.size:
        c95, c99 = np.quantile(finite, [.95, .99], method="inverted_cdf")
        cmean = finite.mean()
        excess = c99 - np.quantile(frames[complete, 2:7], .99, axis=0,
                                  method="inverted_cdf").sum() / 1000
    bounded = np.where(terminal_loss, np.inf, latency / 1000)
    bounds = np.quantile(bounded, [.95, .99], method="inverted_cdf")
    exact_quantiles = []
    for q, bound in zip((.95, .99), bounds):
        if np.isfinite(bound) and not np.any(bounded[censor] <= bound):
            exact_quantiles.append(float(bound))
        elif np.isinf(bound) and not np.any(censor):
            exact_quantiles.append(float(bound))
        else:
            exact_quantiles.append(math.nan)
    exact_mean = math.inf if terminal_loss.any() else (math.nan if censor.any() else cmean)
    return dict(r_mean=exact_mean, r_p95=exact_quantiles[0], r_p99=exact_quantiles[1],
                r_mean_lb=float(np.mean(bounded)), r_p95_lb=float(bounds[0]), r_p99_lb=float(bounds[1]),
                completed_mean=cmean, completed_p95=c95, completed_p99=c99, tail_excess=excess)


def diff(value, ref):
    return value - ref if math.isfinite(value) or math.isfinite(ref) else math.nan


def score_decisions(d, scores, sessions, release_seconds=4):
    sums_met = sessions[:, :, 1].sum(axis=0)
    offered = d.offered_index
    near, far = offered, offered + 2
    m_site = min((near, far), key=lambda arm: scores[arm]["m_mean"])
    m_quality = 1 if scores[1]["m_mean"] <= d.deadline_ms else 0
    r_site = max((near, far), key=lambda arm: sums_met[arm])
    r_quality = max((1, 0), key=lambda arm: sums_met[arm])
    n = len(sessions)
    values = {}
    for name, reference, common, alternative in (
        ("site", r_site, m_site, (near, far)), ("quality", r_quality, m_quality, (0, 1))
    ):
        a, b = alternative
        paired = (sessions[:, b, 1] - sessions[:, a, 1]) / release_seconds
        cis = np.quantile(bootstrap_weights(n) @ paired / n, [.025, .975])
        regret = (sums_met[reference] - sums_met[common]) / (release_seconds * n)
        if regret < 0:
            raise ValueError("Negative same-panel regret")
        values.update({f"{name}_m": ARMS[common], f"{name}_r": ARMS[reference],
                       f"{name}_tie": int(sums_met[a] == sums_met[b]),
                       f"{name}_alt_effect_fps": float(paired.mean()),
                       f"{name}_alt_ci_low": float(cis[0]), f"{name}_alt_ci_high": float(cis[1]),
                       f"{name}_regret_fps": float(regret), f"{name}_regret_share": float(regret / d.fps)})
    return values


def simulate_regime(d, role, out_dir, stage_counts, release_seconds, role_seed, timing_only=False):
    if len(stage_counts) != 1 and timing_only:
        raise ValueError("Timing pilot requires a fixed session count")
    start_wall, start_cpu = time.monotonic(), time.process_time()
    configs = [configurations(d, bool(arm & 1), arm >= 2) for arm in range(4)]
    scores = [model(d, bool(arm & 1), arm >= 2, traces()) for arm in range(4)]
    sessions = []
    frame_batches = [[] for _ in ARMS]
    deadline = d.deadline_ms * 1000
    rng = np.random.default_rng(np.random.SeedSequence([role_seed, int(d.id[1:]), int(d.panel == "grid")]))
    for stage in stage_counts:
        while len(sessions) < stage:
            seed = int(rng.integers(0, 2**63, dtype=np.uint64))
            rows = []
            for arm, inp in enumerate(configs):
                frames = run_session(inp, seed, release_seconds)
                rows.append(session_metrics(frames, deadline))
                frame_batches[arm].append(frames)
            sessions.append(rows)
        measures = np.asarray(sessions)
        p, lo, hi = miss_ci(measures)
        good = np.maximum(p - lo, hi - p) < .01
        if good.all():
            break
    totals = np.nansum(measures, axis=0)
    decision = score_decisions(d, scores, measures, release_seconds)
    for j, arm in enumerate(ARMS):
        stats = summaries(np.concatenate(frame_batches[j], axis=0), deadline)
        M = scores[j]
        M.update(stats)
        M.update(arm=arm, n_sessions=stage, r_miss=float(p[j]), r_miss_lo=float(lo[j]),
                 r_miss_hi=float(hi[j]), precise=int(good[j]), met_fps=float(totals[j, 1] / (release_seconds * stage)),
                 **{field: int(totals[j, i]) for i, field in enumerate(SESSION_FIELDS)
                    if field not in ("lat_p95_us", "lat_p99_us", "tail_excess_us")})
        for key in ("mean", "p95", "p99", "miss"):
            M[f"err_{key}"] = diff(M[f"m_{key}"], M[f"r_{key}"])
        for key in ("p95", "p99", "miss"):
            M[f"err_mm_{key}"] = diff(M[f"mm_{key}"], M[f"r_{key}"])
    record = dict(**asdict(d), role=role, release_seconds=release_seconds, n_sessions=stage,
                  precision_all=int(good.all()), **decision, arms=scores)
    if not timing_only:
        dest = out_dir / f"{d.id}.npz"
        temp = dest.with_suffix(".part")
        with temp.open("wb") as f:
            np.savez_compressed(f, record=json.dumps(record), session=measures,
                                fields=np.asarray(SESSION_FIELDS), arms=np.asarray(ARMS))
        temp.replace(dest)
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return (d.id, stage, time.process_time() - start_cpu, time.monotonic() - start_wall, peak)


def regime(task):
    d, role, out_dir, stage_counts = task
    return simulate_regime(d, role, out_dir, stage_counts, 4, SEEDS[role])


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("role", choices=SEEDS)
    p.add_argument("--workers", type=int, default=1)
    p.add_argument("--root", type=Path, required=True)
    p.add_argument("--ids", type=Path, help="Subset with one regime ID per line for holdout")
    args = p.parse_args()
    if not 1 <= args.workers <= 24:
        p.error("D3 supports 1–24 workers")
    args.root.mkdir(parents=True, exist_ok=True)
    designs = list(sample_designs())
    if args.role == "pilot":
        designs = pilot_candidates(designs)
    if args.ids:
        if args.role != "holdout":
            p.error("--ids is only available for holdout")
        selected = set(args.ids.read_text().split())
        designs = [d for d in designs if d.id in selected]
        if len(designs) != len(selected) or not designs:
            p.error("unknown or empty holdout ID list")
    write_designs(designs, args.root / "design.csv")
    stages = (8,) if args.role == "pilot" else STAGES if args.role == "sweep" else (80,)
    tasks = [(d, args.role, args.root, stages) for d in designs if not (args.root / f"{d.id}.npz").exists()]
    start = time.monotonic()
    print(f"START role={args.role} planned={len(designs)} remaining={len(tasks)} workers={args.workers}", flush=True)
    with ProcessPoolExecutor(max_workers=args.workers,
                             mp_context=multiprocessing.get_context("fork")) as pool:
        for row in pool.map(regime, tasks, chunksize=1):
            print(f"CHECKPOINT {row[0]} sessions={row[1]} cpu_s={row[2]:.3f} wall_s={row[3]:.3f} "
                  f"worker_peak_kib={row[4]}", flush=True)
    print(f"DONE elapsed_s={time.monotonic()-start:.3f}", flush=True)


if __name__ == "__main__":
    main()
