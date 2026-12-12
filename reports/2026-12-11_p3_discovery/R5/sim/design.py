"""D3 factors and mean model. See CHOICES.md for source locators and units."""
import csv
import math
from dataclasses import asdict, dataclass, replace
from functools import cache
from pathlib import Path

import numpy as np
from scipy.stats import qmc

from p3m.radio import Radio

ROOT = Path(__file__).resolve().parent
PATTERNS = (
    ("DDDSU", (14, 14, 14, 10, 0), (0, 0, 0, 2, 14)),
    ("7DS2U", (14,) * 7 + (6, 0, 0), (0,) * 7 + (4, 14, 14)),
    ("6DS3U", (14,) * 6 + (8, 0, 0, 0), (0,) * 7 + (14, 14, 14)),
)
RADIOS = ((40, 15, 216), (40, 30, 106), (80, 30, 217), (100, 30, 273))
SEEDS = {"pilot": 232119, "sweep": 532119, "holdout": 831119}
ARMS = ("near_low", "near_high", "far_low", "far_high")


@dataclass(frozen=True)
class Design:
    id: str
    panel: str
    app: str
    fps: int
    deadline_ms: int
    low_mbps: int
    high_mbps: int
    offered_high: int
    n_ue: int
    bg: float
    bg_mode: str
    bandwidth_mhz: int
    scs_khz: int
    prbs: int
    tdd: str
    mcs: int
    scheduler: str
    cv: float
    rtt_near_ms: float
    rtt_far_ms: float
    stress: int
    gpu_bg: float
    grid_radio_i: int = -1
    grid_gpu_i: int = -1

    @property
    def slot_us(self):
        return 15000 // self.scs_khz

    @property
    def offered_index(self):
        return self.offered_high


def get(value, choices):
    return choices[min(int(value * len(choices)), len(choices) - 1)]


def sample_designs():
    for i, x in enumerate(qmc.Sobol(d=14, scramble=True, seed=313303).random_base2(10)):
        app, fps, deadline = get(x[0], (("AR", 30, 100), ("XR", 60, 20), ("gaming", 60, 50)))
        lo, hi = {
            "AR": ((4, 8), (4, 8)),
            "XR": ((30, 45), (45, 60)),
            "gaming": ((8, 30), (30, 45)),
        }[app][int(x[1] >= 0.5)]
        mhz, scs, prbs = get(x[5], RADIOS)
        tdd = "DDDSU" if scs == 15 else get(x[6], tuple(row[0] for row in PATTERNS))
        ue = 1 + int(12 * x[3])
        yield Design(f"S{i:04d}", "sobol", app, fps, deadline, lo, hi, int(x[2] >= 0.5), ue,
                     0 if ue == 1 else 0.5 * x[4], get(x[13], ("CBR", "FTP")),
                     mhz, scs, prbs, tdd, get(x[7], (12, 18, 23, 27)),
                     get(x[8], ("PF", "RR")), get(x[9], (0.03, 0.105)),
                     get(x[10], (6., 10.25)), get(x[11], (20., 30.81, 35.82)),
                     get(x[12], (20, 40, 60)), get((x[12] * 3) % 1, (0., 15., 30., 60.)))
    # Same radio configuration and load denominators throughout the full grid.
    base = Design("G", "grid", "gaming", 60, 50, 8, 30, 1, 5, 0, "FTP",
                  40, 30, 106, "7DS2U", 12, "PF", 0.105, 6., 30.81, 20, 0.)
    for i, fraction in enumerate(np.linspace(0, .5, 9)):
        for j, jobs in enumerate(np.linspace(0, 60, 9)):
            yield replace(base, id=f"G{i}{j}", bg=float(fraction), gpu_bg=float(jobs),
                          grid_radio_i=i, grid_gpu_i=j)


@cache
def table(prbs, name):
    _, down, up = next(row for row in PATTERNS if row[0] == name)
    dl = Radio("NR", prbs, down, control_symbols=2, dmrs_re=12)
    ul = Radio("NR", prbs, up, dmrs_re=12)
    full = np.asarray([
        [[(replace(radio, dmrs_re=6) if direction == 0 and 0 < mask[t] < 14
           else radio).capacities(mcs, radio.symbols(t))
          for mcs in range(29)] for t in range(len(up))]
        for direction, (radio, mask) in enumerate(((ul, up), (dl, down)))
    ], dtype=np.int32)
    return np.asarray(dl.groups(), dtype=np.int32), full


def sizes(d, high):
    mbps = d.high_mbps if high else d.low_mbps
    video = round(mbps * 1e6 / (8 * d.fps))
    return (video, 5000) if d.app == "AR" else (100, video)


def load_traces(samples):
    levels = {level: {} for level in (0, 20, 40, 60)}
    with samples.open() as file:
        for row in csv.DictReader(file):
            if row["field"] == "inference" and int(row["frame_id"]) != 0:
                data = levels[int(row["contention_label"])].setdefault(row["log"], [])
                data.append(round(1000 * float(row["duration_ms"])))
    arrays = {level: np.asarray(list(files.values()), dtype=np.int32) for level, files in levels.items()}
    for level, data in arrays.items():
        if data.shape != (4, 1799) or (data <= 0).any():
            raise ValueError(f"Invalid steady trace for level {level}: {data.shape}")
    return arrays


def coefficients(d):
    _, caps = table(d.prbs, d.tdd)
    # The reflected symmetric nearest-neighbour walk has uniform stationary MCS.
    mc = slice(max(0, d.mcs - 4), min(29, d.mcs + 5))
    per_slot = caps[:, :, mc, -1].mean(axis=(1, 2))
    full_slot = caps[:, :, mc, -1].max(axis=1).mean(axis=1)
    per_sec = per_slot * 1e6 / d.slot_us
    return per_sec, full_slot


def model(d, offered_high, far, traces):
    size = np.asarray(sizes(d, offered_high))
    per_sec, full_slot = coefficients(d)
    background = d.bg * per_sec
    rates = 0.9 * per_sec * max(1 / d.n_ue, 1 - d.bg)
    rtt = d.rtt_far_ms if far else d.rtt_near_ms
    level = 0 if far else d.stress
    bg_jobs = 0. if far else d.gpu_bg
    service_ms = float(traces[level].mean()) / 1000
    rho_gpu = (d.fps + bg_jobs) * service_ms / 1000
    rho_d = (size * d.fps + background) / (0.9 * per_sec)
    base = float((size / rates).sum() * 1000 + rtt)
    gpu = service_ms / (1 - rho_gpu) if rho_gpu < 1 else math.inf
    mean = base + gpu
    mm_miss = math.exp(-max(0., d.deadline_ms - base) / gpu)
    return dict(m_mean=mean, m_p95=mean, m_p99=mean, m_miss=float(mean > d.deadline_ms),
                mm_p95=base - gpu * math.log(.05), mm_p99=base - gpu * math.log(.01),
                mm_miss=mm_miss, rate_ul=float(rates[0]), rate_dl=float(rates[1]),
                rho_radio=float(max(rho_d)), rho_ul=float(rho_d[0]), rho_dl=float(rho_d[1]),
                rho_gpu=rho_gpu, gpu_service_ms=service_ms, rtt_ms=rtt, ul_B=int(size[0]),
                dl_B=int(size[1]), ul_frame_tbs=float(size[0] / full_slot[0]),
                dl_frame_tbs=float(size[1] / full_slot[1]),
                ul_per_interval_tbs=float(size[0] * d.fps * d.slot_us / (1e6 * full_slot[0])),
                dl_per_interval_tbs=float(size[1] * d.fps * d.slot_us / (1e6 * full_slot[1])),
                deadline_over_interval=d.deadline_ms * d.fps / 1000,
                rtt_over_deadline=rtt / d.deadline_ms)


def configurations(d, high, far):
    groups, caps = table(d.prbs, d.tdd)
    rtt = d.rtt_far_ms if far else d.rtt_near_ms
    ue_config = np.asarray(
        [d.n_ue, caps.shape[1], d.slot_us, d.prbs, int(groups.size), int(d.scheduler == "PF"),
         d.mcs, d.fps, round(1000 * rtt), int(d.bg_mode == "FTP"), *sizes(d, high),
         int(d.app == "AR"), int(d.app != "AR")], dtype=np.int32)
    per_sec, _ = coefficients(d)
    local = np.asarray([d.cv, *(d.bg * per_sec), 0. if far else d.gpu_bg], dtype=float)
    return ue_config, groups, caps, local, 0 if far else d.stress


def pilot_candidates(designs):
    def workload(d):
        n_groups = len(table(d.prbs, d.tdd)[0])
        return d.scs_khz * d.n_ue * (1 + d.bg) * (1 + n_groups / 16) * (1 + d.fps / 60)
    return sorted(designs, key=workload, reverse=True)[:10]


def write_designs(designs, path):
    with path.open("w") as file:
        writer = csv.DictWriter(file, fieldnames=list(asdict(designs[0])))
        writer.writeheader()
        writer.writerows(asdict(d) for d in designs)
