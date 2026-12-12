"""R5 sensitivity for Doan Van Tai, Codex, 11/12/2026, brief R5_review_D3c."""
import csv
import ctypes
import multiprocessing
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from itertools import islice
from pathlib import Path

import numpy as np

from design import ARMS, configurations, model
from grid import make_designs, session_seeds
from run import library, traces
from sweep_cov import COHORT, RELEASE_END

CASES = {"A030060": "laptop", "AR090": "laptop", "AR110": "gcp"}
VARIANTS = {"D3c": (1, 0), "3_cap_only": (3, 0), "3_bler": (3, 1), "unlimited_bler": (-1, 1)}
COUNTS = ("offered", "met", "complete", "lost_ul", "lost_dl", "censored")


def native_counts(native, config, seed, variant, deadline_us):
    cfg, groups, caps, local, stress = config
    services = traces()[stress]
    out = np.empty((COHORT * int(cfg[7]) + 4, 10), dtype=np.int32)
    count = native(cfg, groups, caps, local, services, services.shape[1], seed,
                   out, RELEASE_END, *variant)
    assert 0 < count <= len(out)
    status, latency = out[:count, :2].T
    assert np.isin(status, [0, 1, 2, 3]).all()
    completed = status == 1
    pieces = out[:count][completed, 2:7]
    assert (pieces >= 0).all() and np.array_equal(pieces.sum(axis=1), latency[completed])
    assert (latency[status == 0] > deadline_us).all()
    met = (completed & (latency <= deadline_us)).sum()
    return [count, met, completed.sum(), (status == 2).sum(),
            (status == 3).sum(), (status == 0).sum()]


def run_case(cell, original, wall_limit):
    wall, cpu = time.monotonic(), time.process_time()
    design, facts = make_designs()[cell]
    assert facts["feasible"]
    configs = [configurations(design, bool(j & 1), j >= 2) for j in range(4)]
    means = [model(design, bool(j & 1), j >= 2, traces())["m_mean"] for j in range(4)]
    near, far = design.offered_index, design.offered_index + 2
    site_pick = min((near, far), key=means.__getitem__)
    quality_pick = int(means[1] <= design.deadline_ms)
    native = library().session_harq
    native.argtypes = [*library().session.argtypes, ctypes.c_int, ctypes.c_int, ctypes.c_int]
    native.restype = ctypes.c_int
    with np.load(original / "shards" / CASES[cell] / "out/cells" / f"{cell}.npz") as data:
        seeds = data["seeds"]
        assert list(islice(session_seeds(cell), len(seeds))) == seeds.tolist()
        assert tuple(data["fields"][:len(COUNTS)]) == COUNTS
        reference = data["session"][:, :, :len(COUNTS)]
    rows = []
    n = len(seeds)
    # Fixed panel of all original seeds. Bootstrap the paired counts by session.
    weights = np.random.default_rng(np.random.SeedSequence([917023, n])).multinomial(
        n, np.full(n, 1 / n), size=600
    )
    for label, variant in VARIANTS.items():
        panel = []
        for seed in seeds:
            if time.monotonic() > wall_limit:
                raise TimeoutError(f"R5 wall budget reached for {cell} {label}")
            panel.append([native_counts(native, cfg, int(seed), variant, design.deadline_ms * 1000)
                          for cfg in configs])
        panel = np.asarray(panel)
        if label == "D3c":
            np.testing.assert_array_equal(panel, reference)
        else:
            np.testing.assert_array_equal(panel[:, :, 0], reference[:, :, 0])
        if label == "unlimited_bler":
            assert not panel[:, :, 3:5].any()
        np.savez_compressed(Path(__file__).parent / "results" / f"{cell}_{label}.npz",
                            seeds=seeds, session=panel, arms=ARMS, fields=COUNTS)
        totals = panel.sum(axis=0)
        n_seconds = n * COHORT
        boot_met = weights @ panel[:, :, 1] / n_seconds
        regret = {}
        for decision, pair, chosen in (("site", (near, far), site_pick),
                                       ("quality", (0, 1), quality_pick)):
            alternate = next(j for j in pair if j != chosen)
            delta = (totals[alternate, 1] - totals[chosen, 1]) / n_seconds
            lo, hi = np.quantile(boot_met[:, alternate] - boot_met[:, chosen], [.025, .975])
            regret.update({f"{decision}_pick": ARMS[chosen], f"{decision}_signed_fps": delta,
                           f"{decision}_regret_fps": max(0., delta),
                           f"{decision}_regret_lo": max(0., lo),
                           f"{decision}_regret_hi": max(0., hi)})
        for j, arm in enumerate(ARMS):
            offered, met = totals[j, :2]
            rows.append({"cell": cell, "variant": label, "arm": arm, "sessions": n,
                         **dict(zip(COUNTS, totals[j], strict=True)), "miss_share": 1 - met / offered,
                         "met_fps": met / n_seconds, **regret})
        print(f"{cell} {label} {n} sessions x 4 arms done, "
              f"cumulative CPU {time.process_time() - cpu:.2f} s", flush=True)
    return rows, time.monotonic() - wall, time.process_time() - cpu


def main():
    start = time.monotonic()
    original = Path(sys.argv[1])
    result = []
    # Avoid the forkserver and resource tracker helper processes on Python 3.14.
    with ProcessPoolExecutor(max_workers=3, mp_context=multiprocessing.get_context("fork")) as pool:
        jobs = [pool.submit(run_case, cell, original, start + 1100) for cell in CASES]
        for cell, job in zip(CASES, jobs, strict=True):
            rows, wall, cpu = job.result()
            result.extend(rows)
            print(f"{cell}: baseline 6 integer statistics per session and arm MATCH, "
                  f"wall={wall:.2f} s CPU={cpu:.2f} s", flush=True)
    with open(Path(__file__).parent / "results" / "harq.csv", "w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=result[0])
        writer.writeheader()
        writer.writerows(result)
    print(f"PASS {len(result)} arm summaries, total wall={time.monotonic() - start:.2f} s",
          flush=True)


if __name__ == "__main__":
    main()
