"""Paired R4 replay with release-time and queue diagnostics."""
import csv
import ctypes as c
from pathlib import Path

import numpy as np

from design import configurations
from long import load_designs
from run import MATRIX, FLOATS, session_metrics, traces


R4 = Path(__file__).resolve().parents[1]
D3B = Path.home() / "papers/r2/p3disc/D3b"
CASES = ("S0599", "S0959")
# Cohort, warm-up, drain, app start, bypass app startup control, continue BE during drain.
VARIANTS = {
    "base64": (64, 1, 5, 0, 0, 0),
    "base4_reseed64": (4, 1, 5, 0, 0, 0),
    "drain4": (4, 1, 10, 0, 0, 1),
    "drain64": (64, 1, 10, 0, 0, 1),
    "warm8": (64, 8, 5, 0, 0, 0),
    "background8": (64, 8, 5, 7, 0, 0),
    "no_startup_sr_harq": (64, 1, 5, 0, 1, 0),
    "gpu_bg15": (64, 1, 5, 0, 0, 0),
}
RADIO = ("app_ul_bytes", "be_ul_bytes", "full_tbs_ul_bytes", "available_ul_prb",
         "granted_app_ul_prb", "granted_cell_ul_prb", "served_app_ul_bytes",
         "app_tb_failures", "app_pending_retry_slots", "app_sr_events",
         "app_sr_ready_wait_sum_us", "app_ul_backlog_sum_slot_bytes",
         "app_gpu_work_us", "be_gpu_work_us")
FRAMES = ("offered", "ontime", "complete", "lost_ul", "lost_dl", "censored",
          "ul_pass", "gpu_wait_sum_us", "ul_delay_sum_us")


def native():
    lib = c.CDLL(str(R4 / "sim/slot.so"))
    integer_bins = np.ctypeslib.ndpointer(dtype=np.int64, flags="C_CONTIGUOUS")
    lib.diagnostic_session.argtypes = [MATRIX, MATRIX, MATRIX, FLOATS, MATRIX, c.c_int,
                                       c.c_uint64, MATRIX, *([c.c_int] * 6), MATRIX, integer_bins]
    lib.diagnostic_session.restype = c.c_int
    return lib.diagnostic_session


def pair_interval(samples, weights):
    return np.quantile(weights @ samples / samples.size, (.025, .975))


def segments(desc, duration):
    yield "all", 0, duration
    if duration == 64:
        for start, end in ((0, 4), (0, 16), (4, 16), (16, 32), (32, 48), (48, 64)):
            yield f"{start}-{end}", start, end


def replay(simulate, design, arm, seeds, variant, checkpoint):
    args = VARIANTS[variant]
    seconds, warm, _, app_start, _, _ = args
    cfg, groups, caps, params, stress = configurations(design, arm == 1, False)
    if variant == "gpu_bg15":
        params[3] = 15
    service = traces()[stress]
    frame_bins = np.zeros((len(seeds), seconds, len(FRAMES)), dtype=np.int64)
    radio_bins = np.zeros((len(seeds), warm + seconds, len(RADIO)), dtype=np.int64)
    check = []
    for i, seed in enumerate(seeds):
        data = np.zeros((seconds * design.fps + 4, 9), np.int32)
        releases = np.zeros(len(data), np.int32)
        count = simulate(cfg, groups, caps, params, service, service.shape[1], int(seed),
                         data, *args, releases, radio_bins[i])
        status, elapsed, ul_delay, _, wait = data[:count, :5].T
        assert count > 0 and np.all(np.diff(releases[:count]) >= 0)
        assert not np.any((status == 0) & (elapsed <= design.deadline_ms * 1000))
        second = releases[:count] // 1_000_000 - warm
        assert np.all((0 <= second) & (second < seconds))
        all_frames = np.ones(count, dtype=bool)
        met = (status == 1) & (elapsed <= design.deadline_ms * 1000)
        ul_pass = ul_delay >= 0
        stats = ((all_frames, None), (met, None), (status == 1, None),
                 (status == 2, None), (status == 3, None), (status == 0, None),
                 (ul_pass, None), (wait >= 0, wait), (ul_pass, ul_delay))
        for j, (mask, values) in enumerate(stats):
            frame_bins[i, :, j] = np.bincount(second[mask],
                weights=None if values is None else values[mask], minlength=seconds)
        if variant == "base64":
            check.append(session_metrics(data[:count], design.deadline_ms * 1000))
    if check:
        np.testing.assert_array_equal(check, checkpoint[:, arm, :])
    return frame_bins, radio_bins


def main():
    simulate = native()
    designs = load_designs()
    with (D3B / "results/regime_manifest.csv").open() as source:
        paths = {(r["id"], int(r["release_seconds"])): r["path"] for r in csv.DictReader(source)}
    summaries, profiles, warmup = [], [], []
    for rid in CASES:
        design = designs[rid]
        with np.load(paths[rid, 64], allow_pickle=False) as block:
            checkpoint = block["session"]
        n = len(checkpoint)
        rng = np.random.default_rng(np.random.SeedSequence([6417531, int(rid[1:]), 0]))
        seeds = rng.integers(0, 2**63, n, dtype=np.uint64)
        weights = np.random.default_rng(917023).multinomial(n, np.full(n, 1 / n), size=10000)
        for name, (duration, warm, _, app_start, _, _) in VARIANTS.items():
            counts, telemetry = map(np.stack, zip(*[
                replay(simulate, design, arm, seeds, name, checkpoint) for arm in (0, 1)
            ], strict=True))
            np.testing.assert_array_equal(counts[0, :, :, 0], counts[1, :, :, 0])
            for window, start, end in segments(name, duration):
                span = end - start
                raw = counts[:, :, start:end, :].sum(axis=2)
                radio = telemetry[:, :, warm + start:warm + end, :].sum(axis=2)
                delta = 100 * (raw[0, :, 1] - raw[1, :, 1]) / (span * design.fps)
                lo, hi = pair_interval(delta, weights)
                print(rid, name, window, f"{delta.mean():+.3f} [{lo:+.3f},{hi:+.3f}] pp", flush=True)
                for arm in (0, 1):
                    f, r = raw[arm].sum(axis=0), radio[arm].sum(axis=0)
                    summaries.append(dict(id=rid, variant=name, window=window, sessions=n,
                        mbps=(4, 8)[arm], ontime_fps=f[1] / (n * span),
                        margin_pp=delta.mean(), margin_lo=lo, margin_hi=hi,
                        **dict(zip(FRAMES, f, strict=True)),
                        **dict(zip(RADIO, r, strict=True))))
            for arm in (0, 1):
                for second, values in enumerate(telemetry[arm, :, :warm, :].sum(axis=0)):
                    warmup.append(dict(id=rid, variant=name, mbps=(4, 8)[arm], sessions=n,
                        physical_second=second, app_second=second - app_start,
                        **dict(zip(RADIO, values, strict=True))))
                for second, f in enumerate(counts[arm].sum(axis=0)):
                    r = telemetry[arm, :, warm + second, :].sum(axis=0)
                    profiles.append(dict(id=rid, variant=name, mbps=(4, 8)[arm], sessions=n,
                        cohort_second=second, app_second=second + warm - app_start,
                        ontime_fps=f[1] / n,
                        **dict(zip(FRAMES, f, strict=True)), **dict(zip(RADIO, r, strict=True))))
        print(f"{rid} native baseline parity {n * 2}/{n * 2} arm-session vectors", flush=True)
    for name, rows in (("flip_summary", summaries), ("flip_profile", profiles), ("flip_warmup", warmup)):
        with (R4 / f"{name}.csv").open("w", newline="") as dest:
            writer = csv.DictWriter(dest, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)


if __name__ == "__main__":
    main()
