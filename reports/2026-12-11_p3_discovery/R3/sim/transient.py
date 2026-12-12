"""Replay the two D3 decisions on paired holdout seeds across release windows."""
import csv
import ctypes
from concurrent.futures import ProcessPoolExecutor
from dataclasses import fields
from functools import cache
from multiprocessing import get_context
from pathlib import Path

import numpy as np

from design import ARMS, SEEDS, Design, configurations
from run import FLOATS, MATRIX, session_metrics, traces


HERE = Path(__file__).resolve().parent
HOLDOUT = Path.home() / "papers/r2/p3disc/D3/raw/holdout"
CASES = {"S0331": (1, 0), "S0798": (2, 0)}  # M-common arm, sweep reference arm
LENGTHS = (4, 16, 64)
N = 80


@cache
def native_library():
    lib = ctypes.CDLL(str(HERE / "slot_duration.so"))
    lib.session.argtypes = [MATRIX, MATRIX, MATRIX, FLOATS, MATRIX, ctypes.c_int,
                            ctypes.c_uint64, MATRIX]
    lib.session.restype = ctypes.c_int
    return lib


def simulate(task):
    design, seconds = task
    arm_indices = CASES[design.id]
    inputs = []
    for arm in arm_indices:
        cfg, groups, caps, local, stress = configurations(design, bool(arm & 1), arm >= 2)
        cfg = np.append(cfg, np.int32(seconds))
        services = traces()[stress]
        inputs.append((cfg, groups, caps, local, services))
    seed_base = (SEEDS["holdout"], int(design.id[1:]), 0)
    rng = np.random.default_rng(np.random.SeedSequence(seed_base))
    seeds = rng.integers(0, 2**63, size=N, dtype=np.uint64)
    deadline_us = design.deadline_ms * 1000
    checkpoint = None
    if seconds == 4:
        with np.load(HOLDOUT / f"{design.id}.npz", allow_pickle=False) as original:
            checkpoint = original["session"]
            assert tuple(original["arms"]) == ARMS
    met_by_session = []
    rows = []
    parity = 0
    for session, seed in enumerate(seeds):
        arm_met = []
        windows = []
        for arm, (cfg, groups, caps, local, services) in zip(arm_indices, inputs, strict=True):
            store = np.zeros((seconds * design.fps + 4, 10), dtype=np.int32)
            n = native_library().session(cfg, groups, caps, local, services, services.shape[1],
                                         int(seed), store)
            assert 0 < n <= len(store)
            frames = store[:n]
            if checkpoint is not None:
                np.testing.assert_array_equal(session_metrics(frames[:, :9], deadline_us),
                                              checkpoint[session, arm])
                parity += 1
            status, latency = frames[:, :2].T
            assert not ((status == 0) & (latency <= deadline_us)).any()
            met = (status == 1) & (latency <= deadline_us)
            release = frames[:, 9]
            assert np.all(np.diff(release) >= 0)
            second = (release - 1_000_000) // 1_000_000
            assert np.all((second >= 0) & (second < seconds))
            windows.append(np.bincount(second, minlength=seconds))
            arm_met.append(int(met.sum()))
            gpu_wait = frames[:, 4]
            ul_latency = frames[:, 2]
            window_stats = zip(
                windows[-1], np.bincount(second[met], minlength=seconds),
                np.bincount(second[status == 1], minlength=seconds),
                np.bincount(second[status == 2], minlength=seconds),
                np.bincount(second[status == 3], minlength=seconds),
                np.bincount(second[status == 0], minlength=seconds),
                np.bincount(second[gpu_wait >= 0], minlength=seconds),
                np.bincount(second[gpu_wait >= 0], weights=gpu_wait[gpu_wait >= 0], minlength=seconds),
                np.bincount(second[ul_latency >= 0], minlength=seconds),
                np.bincount(second[ul_latency >= 0], weights=ul_latency[ul_latency >= 0], minlength=seconds),
                strict=True,
            )
            for i, stats in enumerate(window_stats, start=1):
                rows.append((design.id, seconds, session, int(seed), ARMS[arm], i,
                             *map(int, stats)))
        np.testing.assert_array_equal(*windows)
        met_by_session.append(arm_met)
    met_by_session = np.asarray(met_by_session)
    difference = (met_by_session[:, 1] - met_by_session[:, 0]) / seconds
    resample = np.random.default_rng(917023).integers(N, size=(10_000, N))
    lo, hi = np.quantile(difference[resample].mean(axis=1), [.025, .975])
    summary = (design.id, seconds, N, ARMS[arm_indices[0]], ARMS[arm_indices[1]],
               *met_by_session.sum(axis=0), *(met_by_session.mean(axis=0) / seconds),
               max(0, difference.mean()), difference.mean(), lo, hi, parity)
    return summary, rows


def main():
    designs = []
    with (HOLDOUT / "design.csv").open() as file:
        for row in csv.DictReader(file):
            if row["id"] in CASES:
                designs.append(Design(**{f.name: f.type(row[f.name]) for f in fields(Design)}))
    assert {d.id for d in designs} == CASES.keys()
    tasks = [(d, seconds) for d in designs for seconds in LENGTHS]
    results = []
    with ProcessPoolExecutor(max_workers=4, mp_context=get_context("fork")) as pool:
        for summary, rows in pool.map(simulate, tasks):
            print(*summary, flush=True)
            results.append((summary, rows))
    with (HERE.parent / "transient.csv").open("w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(("id", "cohort_s", "sessions", "m_arm", "ref_arm", "m_met", "ref_met",
                         "m_met_fps", "ref_met_fps", "regret_fps", "signed_diff_fps",
                         "diff_paired95_lo", "diff_paired95_hi", "holdout_parity"))
        writer.writerows(summary for summary, _ in results)
    with (HERE.parent / "transient_windows.csv").open("w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(("id", "cohort_s", "session", "seed", "arm", "second", "offered", "met",
                         "complete", "lost_ul", "lost_dl", "censored", "gpu_ingress",
                         "gpu_wait_sum_us", "ul_complete", "ul_latency_sum_us"))
        writer.writerows(row for _, rows in results for row in rows)


if __name__ == "__main__":
    main()
