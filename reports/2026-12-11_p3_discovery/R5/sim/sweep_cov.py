"""Run paired 64-second sessions with atomic per-cell checkpoints."""
import argparse
import ctypes
import json
import math
import multiprocessing
import resource
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from dataclasses import asdict
from pathlib import Path

import numpy as np

from design import ARMS, configurations, model
from grid import make_designs, session_seeds
from run import (MATRIX, SESSION_FIELDS, bootstrap_weights, diff, library, miss_ci,
                 session_metrics, summaries, traces)

COHORT = 64
RELEASE_END = 65_000_000
STOP = 70_000_000
PDB = 10_000
STAGES = (20, 40, 80, 160, 320, 384, 640)
XR_FIELDS = ["released", "offered", "met", "complete", "lost_dl", "censored",
             "unresolved", "lost_ul", "not_at_gnb", "lat_sum_us"]


def frames_from_seed(inputs, seed, end=RELEASE_END):
    cfg, groups, caps, local, stress = inputs
    service = traces()[stress]
    method = library().session_window
    method.argtypes = [*library().session.argtypes, ctypes.c_int]
    method.restype = ctypes.c_int
    out = np.empty(((end // 1_000_000 - 1) * int(cfg[7]) + 4, 10), dtype=np.int32)
    length = method(cfg, groups, caps, local, service, service.shape[1], seed, out, end)
    if not 0 < length <= len(out):
        raise ValueError(f"Invalid native frame count: {length}")
    return out[:length]


def xr_stats(frames):
    status, arrival = frames[:, 0], frames[:, 9]
    entered = (arrival >= 0) & (arrival < STOP)
    complete = status == 1
    lost = status == 3
    if np.any((complete | lost) & ~entered):
        raise ValueError("DL completed or lost before gNB arrival")
    delay = frames[complete, 6]
    censor = entered & (status == 0)
    unresolved = censor & (STOP - arrival <= PDB)
    return [len(frames), entered.sum(), (delay <= PDB).sum(), complete.sum(), lost.sum(),
            censor.sum(), unresolved.sum(), (status == 2).sum(), (~entered).sum(), delay.sum()]


def score_decisions(d, scores, measures, window=COHORT):
    totals = measures[:, :, 1].sum(axis=0)
    n = len(measures)
    near, far = d.offered_index, d.offered_index + 2
    m_site = min((near, far), key=lambda arm: scores[arm]["m_mean"])
    m_quality = 1 if scores[1]["m_mean"] <= d.deadline_ms else 0
    r_site = max((near, far), key=lambda arm: totals[arm])
    r_quality = max((1, 0), key=lambda arm: totals[arm])
    values = {}
    for name, a, b, common, reference in (
        ("site", near, far, m_site, r_site), ("quality", 0, 1, m_quality, r_quality)
    ):
        alternate = b if common == a else a
        paired = (measures[:, alternate, 1] - measures[:, common, 1]) / window
        bootstrap = bootstrap_weights(n) @ paired / n
        lo, hi = np.quantile(bootstrap, [.025, .975])
        rate = (totals[reference] - totals[common]) / (n * window)
        if rate < 0:
            raise ValueError("Negative same-panel regret")
        values.update({f"{name}_m": ARMS[common], f"{name}_r": ARMS[reference],
                       f"{name}_tie": int(totals[a] == totals[b]),
                       f"{name}_signed_fps": float(paired.mean()),
                       f"{name}_signed_lo": float(lo), f"{name}_signed_hi": float(hi),
                       f"{name}_regret_fps": float(rate), f"{name}_regret_share": float(rate / d.fps),
                       f"{name}_regret_lo": max(0., float(lo)),
                       f"{name}_regret_hi": max(0., float(hi))})
    return values


def write_checkpoint(dest, **arrays):
    temp = dest.with_suffix(".part")
    with temp.open("wb") as f:
        np.savez_compressed(f, **arrays)
    temp.replace(dest)


def finish_arm(score, arm, j, stats, p, lo, hi, good, n, frame_batches, deadline):
    frames = np.concatenate(frame_batches[j])[:, :9]
    totals = np.nansum(stats[:, j, :], axis=0)
    data = {key: int(val) for key, val in zip(SESSION_FIELDS, totals)
            if key not in ("lat_p95_us", "lat_p99_us", "tail_excess_us")}
    score.update(summaries(frames, deadline), **data)
    score.update(arm=arm, n_sessions=n, r_miss=float(p[j]), r_miss_lo=float(lo[j]),
                 r_miss_hi=float(hi[j]), precise=int(good[j]), met_fps=data["met"] / (COHORT * n))
    for key in ("mean", "p95", "p99", "miss"):
        score[f"err_{key}"] = diff(score[f"m_{key}"], score[f"r_{key}"])
    components = ("ul", "rtt", "gpu_q", "gpu_s", "dl")
    complete_miss = stats[:, j, 2] - stats[:, j, 1]
    weights = bootstrap_weights(n)
    denominator = weights @ complete_miss
    for kind, offset in (("largest", 10), ("removable", 15)):
        for idx, component in enumerate(components):
            name = f"{kind}_{component}_share"
            numerator = weights @ stats[:, j, offset + idx]
            valid = denominator > 0
            share = numerator[valid] / denominator[valid]
            score[name] = data[f"{kind}_{component}"] / complete_miss.sum() if complete_miss.sum() else None
            score[f"{name}_lo"], score[f"{name}_hi"] = (
                map(float, np.quantile(share, [.025, .975])) if len(share) else (None, None))
    for kind in ("lost_ul", "lost_dl", "censored"):
        share = (weights @ stats[:, j, SESSION_FIELDS.index(kind)]) / (weights @ stats[:, j, 0])
        score[f"{kind}_share"] = data[kind] / data["offered"]
        score[f"{kind}_share_lo"], score[f"{kind}_share_hi"] = map(float, np.quantile(share, [.025, .975]))


def finish_xr(score, arm, j, stats, p, lo, hi, good, n):
    counts = {key: int(value) for key, value in zip(XR_FIELDS, stats[:, j, :].sum(axis=0))}
    return dict(arm=arm, n_sessions=n, **counts, precise=int(good[j]), pdb_ms=PDB / 1000,
                r_miss_lower_bound=float(p[j]), r_miss_upper_bound=(
                    (counts["offered"] - counts["met"]) / counts["offered"] if counts["offered"] else None),
                r_miss_lo=float(lo[j]), r_miss_hi=float(hi[j]),
                m_mean_dl_ms=1000 * score["dl_B"] / score["rate_dl"],
                m_miss=float(1e6 * score["dl_B"] / score["rate_dl"] > PDB),
                r_completed_mean_ms=counts["lat_sum_us"] / (1000 * counts["complete"]) if counts["complete"] else None,
                rho_radio=score["rho_radio"], rho_ul=score["rho_ul"], rho_dl=score["rho_dl"],
                rho_gpu=score["rho_gpu"])


def xr_ci(stats):
    if np.any(stats[:, :, 1].sum(axis=0) == 0):
        shape = stats.shape[1]
        return np.full(shape, np.nan), np.zeros(shape), np.ones(shape)
    offered, met, unknown = stats[:, :, 1], stats[:, :, 2], stats[:, :, 6]
    # Use harmless zero-weight resamples only as missing mass when an arm never reaches gNB.
    if np.any(offered == 0):
        raise ValueError("XR precision requires an arrival in every session-arm")
    p, _, hi = miss_ci(np.stack((offered, met), axis=2))
    lower_p, lo, _ = miss_ci(np.stack((offered, met + unknown), axis=2))
    return lower_p, lo, hi


def task(d, facts, out, pilot_path, pilot_only):
    start, cpu = time.monotonic(), time.process_time()
    seeds = session_seeds(d.id)
    configs = [configurations(d, bool(j & 1), j >= 2) for j in range(4)]
    scores = [model(d, bool(j & 1), j >= 2, traces()) for j in range(4)]
    is_xr = d.app == "XR"
    deadline = d.deadline_ms * 1000
    frame_batches, rows, used_seeds = [[], [], [], []], [], []

    def add(seed, frames):
        used_seeds.append(seed)
        row = []
        for j, batch in enumerate(frames):
            frame_batches[j].append(batch)
            row.append(xr_stats(batch) if is_xr else session_metrics(batch[:, :9], deadline))
        rows.append(row)

    if not pilot_only and pilot_path and (pilot_path / f"{d.id}.npz").exists():
        with np.load(pilot_path / f"{d.id}.npz", allow_pickle=False) as saved:
            batch_lists = [np.split(saved[f"frames{j}"], saved[f"ends{j}"][:-1]) for j in range(4)]
            for recorded, batches in zip(saved["seeds"], zip(*batch_lists), strict=True):
                seed = next(seeds)
                if recorded != seed:
                    raise ValueError(f"Pilot seed mismatch for {d.id}")
                add(seed, batches)
    for n in ((20,) if pilot_only else STAGES):
        while len(rows) < n:
            seed = next(seeds)
            add(seed, [frames_from_seed(inp, seed) for inp in configs])
        measures = np.asarray(rows)
        if pilot_only:
            arrays = {f"frames{j}": np.concatenate(batches) for j, batches in enumerate(frame_batches)}
            arrays.update({f"ends{j}": np.cumsum([len(b) for b in batches])
                           for j, batches in enumerate(frame_batches)})
            write_checkpoint(out / f"{d.id}.npz", seeds=used_seeds, **arrays)
            break
        p, lo, hi = xr_ci(measures) if is_xr else miss_ci(measures)
        good = (np.maximum(p - lo, hi - p) <= .01) & np.isfinite(p)
        if good.all():
            break

    if not pilot_only:
        if is_xr:
            scores = [finish_xr(score, arm, j, measures, p, lo, hi, good, n)
                      for j, (arm, score) in enumerate(zip(ARMS, scores))]
            decision = {}
        else:
            decision = score_decisions(d, scores, measures)
            for j, (arm, score) in enumerate(zip(ARMS, scores)):
                finish_arm(score, arm, j, measures, p, lo, hi, good, n, frame_batches, deadline)
        record = dict(asdict(d) | facts, role="grid_cov", n_sessions=n, precision_all=int(good.all()),
                      **decision, arms=scores)
        write_checkpoint(out / f"{d.id}.npz", record=json.dumps(record), seeds=used_seeds,
                         session=measures, fields=np.asarray(XR_FIELDS if is_xr else SESSION_FIELDS),
                         arms=np.asarray(ARMS))
    return dict(id=d.id, n_sessions=n, cpu_s=time.process_time() - cpu, wall_s=time.monotonic() - start,
                peak_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ids", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--workers", type=int, required=True)
    parser.add_argument("--pilot-cache", type=Path)
    parser.add_argument("--pilot", action="store_true")
    args = parser.parse_args()
    if args.workers < 1:
        parser.error("At least one worker is required")
    designs = make_designs()
    ids = args.ids.read_text().split()
    if not ids or len(set(ids)) != len(ids):
        parser.error("IDs must be nonempty and unique")
    if any(cell not in designs or not designs[cell][1]["feasible"] for cell in ids):
        parser.error("Unknown or infeasible ID")
    args.output.mkdir(parents=True, exist_ok=True)
    print(json.dumps(dict(start_utc=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                          ids=ids, workers=args.workers, pilot=args.pilot)), flush=True)
    with ProcessPoolExecutor(max_workers=args.workers, mp_context=multiprocessing.get_context("fork")) as pool:
        pending = [pool.submit(task, *designs[cell], args.output, args.pilot_cache, args.pilot)
                   for cell in ids if not (args.output / f"{cell}.npz").exists()]
        for future in as_completed(pending):
            print(json.dumps(future.result()), flush=True)
    print(json.dumps(dict(end_utc=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()))), flush=True)


if __name__ == "__main__":
    main()
