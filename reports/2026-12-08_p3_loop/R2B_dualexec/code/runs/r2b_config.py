"""R2B cells, fixed observation horizon, and reproducible local panels."""

from dataclasses import asdict, dataclass, replace
from itertools import product
from math import ceil, floor

from p3m.config import m2_entries
from p3m.dualexec import REPLAY_HIGH, replay_mean
from p3m.migration import slots
from runs.e3_config import REGIMES, scenario_for

BUDGETS = (2, 5, 10, 20, 40)
APP = (10, 15, 20)
CV = (0, 0.25, 0.5, 1)
HOLD = (0, 5, 10, 20)
LIMIT = (50, 100, 200)
TRIGGERS = tuple((trigger, x, limit) for trigger, x_values in
                 (("maintenance", (0,)), ("mobility", (0, 2, 5, 10, 20)))
                 for x, limit in product(x_values, LIMIT))
TRAIN = tuple(range(18000, 18010))
EXPLORE = tuple(range(28000, 28010))


@dataclass(frozen=True)
class Cell:
    mb: float = 2.3
    dynamic: float = 0.041
    bw: int = 1
    overhead: int = 10
    cv: float = 0.5
    fps: int = 60
    app: int = 15
    load: float = 0.7
    rivals: int = 1
    trigger: str = "maintenance"
    x: int = 0
    limit: int = 50
    hold: int = 10
    profile: str = REGIMES[0]
    warm: int = 5

    @property
    def name(self):
        return "_".join(map(str, asdict(self).values()))

    @property
    def reviewer(self):
        return (self.mb, self.bw, self.overhead, self.limit) == (2.3, 1, 10, 50)

    @property
    def region(self):
        if (self.mb <= 10 and self.bw == 1 and self.x <= 10 and self.hold <= 10
                and self.mb * self.dynamic * 50 <= 30):
            return "source_anchored"
        return "sensitivity"

    @property
    def change_bound(self):
        copy_ms = 8 * self.mb / self.bw
        # M10 jitter can move releases 4 ms at each endpoint; include the last
        # frame period, max physical path, selected max hold, and feedback.
        max_buffer = ceil((copy_ms + 8) * self.fps / 1000) + 2
        replay_scale = REPLAY_HIGH if self.cv else 1
        replay_bound = copy_ms + replay_scale * replay_mean(self.warm, self.fps, max_buffer)
        stop_copy_bound = self.limit + copy_ms + self.overhead
        return ceil(max(replay_bound, stop_copy_bound) + 1000 / self.fps + 8 + self.x + 3 + 20 + 1)


def scenario(cell):
    base = scenario_for(dict(regime=cell.profile, generator="G3", competitors=cell.rivals,
                             axis=None, magnitude=None, clock="release", harq=False))
    slot = base.radio.slot_ms
    radio_params = m2_entries()["regimes"][cell.profile]["value"]
    protected = radio_params["protected"]
    rival = radio_params["rival"]
    protected_mean = protected["bitrate_mbps"] * 1e6 / (8 * cell.fps)
    rival_mean = rival["bitrate_mbps"] * 1e6 / (8 * cell.fps)
    duration = cell.change_bound + 200
    score_end = base.traffic.cutover + slots(duration, slot) + 1
    source_end = score_end + base.traffic.frame_jitter + 1
    traffic = replace(base.traffic, generator="none", fps=cell.fps,
                      frame_mean=round(protected_mean),
                      frame_sd=round(base.traffic.frame_sd * protected["fps"] / cell.fps),
                      rival_frame_mean=round(rival_mean),
                      rival_frame_sd=round(base.traffic.rival_frame_sd * rival["fps"] / cell.fps),
                      deadline=slots(cell.app, slot), offered_stop=source_end, competitor_stop=source_end)
    stop = source_end + max(traffic.deadline, traffic.rival_deadline) + slots(30, slot)
    return replace(base, traffic=traffic, score_start=base.traffic.cutover - slots(50, slot),
                   score_end=score_end, stop=stop)


def full_cells():
    for mb, dynamic, bw, overhead, cv, fps, app, load, rivals, tr, hold, profile in product(
            (2.3, 10, 50), (.041, .2), (1, 10), (2, 5, 10), CV, (60, 90),
            APP, (.7, .9), (1, 4), TRIGGERS, HOLD, REGIMES):
        yield Cell(mb, dynamic, bw, overhead, cv, fps, app, load, rivals, *tr, hold, profile)


def pilot_cells():
    return (Cell(), Cell(mb=50, dynamic=.2, bw=1, overhead=10, cv=1, fps=90, app=20,
                        load=.9, rivals=4, trigger="mobility", x=20, limit=200, hold=20,
                        profile=REGIMES[2]),
            Cell(mb=50, dynamic=.2, bw=10, overhead=10, cv=1, fps=90, app=20,
                 load=.9, rivals=4, trigger="mobility", x=20, limit=200, hold=20,
                 profile=REGIMES[2]))


def core_cells():
    base = Cell()
    matched = [
        replace(base, cv=cv, trigger=tr, x=x, hold=hold)
        for cv, (tr, x, hold) in product(CV, (("maintenance", 0, 10), ("mobility", 5, 10)))
    ]
    mixed = [
        replace(base, mb=2.3, bw=10, overhead=2, fps=90, load=.9, rivals=4, limit=100, hold=0),
        replace(base, mb=10, dynamic=.2, overhead=5, fps=90, app=10, load=.9, rivals=4,
                trigger="mobility", x=2, limit=200, hold=5, profile=REGIMES[1]),
        replace(base, mb=50, dynamic=.2, bw=10, overhead=5, cv=1, fps=90, app=20, load=.9,
                trigger="mobility", x=20, limit=200, hold=20, profile=REGIMES[2]),
        replace(base, mb=50, dynamic=.041, bw=1, overhead=2, cv=.25, load=.7,
                trigger="mobility", x=10, limit=100, hold=5),
        replace(base, mb=10, dynamic=.041, bw=1, overhead=5, cv=1, fps=60, app=20, load=.9,
                trigger="mobility", x=10, limit=200, hold=20),
        replace(base, mb=10, dynamic=.041, bw=10, overhead=10, cv=0, fps=90, app=10, load=.9,
                trigger="maintenance", x=0, limit=100, hold=20, profile=REGIMES[1]),
    ]
    return tuple(dict.fromkeys((*matched, *mixed)))


def hold_cells():
    base = Cell(cv=1, trigger="mobility", hold=0)
    combinations = (*product((0, 5, 10), HOLD), *product((2, 20), (0, 20)))
    return tuple(replace(base, x=x, hold=h) for x, h in combinations)


def reviewer_cells():
    return tuple(cell for cell in core_cells() if cell.reviewer)


def replay_cells():
    return tuple(replace(Cell(cv=1, trigger="mobility", x=5), warm=warm, cv=cv)
                 for warm, cv in product((2, 10), (0, 1)))


def caps(budget, fractions):
    # Floor to the M10 half-ms grid so every scheduled cap respects its budget.
    return tuple(dict.fromkeys(floor(2 * budget * ratio + 1e-9) / 2 for ratio in fractions))


def options(cell, family, budget):
    if family == "B1":
        return tuple(product((0.5, 2, 5), (1, 3)))
    if family == "B3":
        return tuple(product(caps(budget, (0, .25, .5, 1)), ("both", "source", "deadline")))
    cap = caps(budget, (0, .25, .5, 1))
    if family == "B3h":
        return tuple(product(cap, (cell.hold, min(20, 2 * cell.hold))))
    if family == "B3t":
        return tuple(product(cap, (0, cell.hold / 2)))
    return tuple(product(cap, (0, .5, 1)))
