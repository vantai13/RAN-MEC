"""Experiment manifest. The local design balances levels; cloud has the Cartesian grid."""
from dataclasses import asdict, dataclass, replace
from itertools import product

from runs.e3_config import REGIMES, scenario_for
from p3m.migration import slots


@dataclass(frozen=True)
class Cell:
    mb: float
    dynamic: float
    gb_s: int
    overhead: int
    fps: int
    budget: int
    load: float
    rivals: int
    trigger: str
    penalty: int
    limit: int
    dirty: str
    update_hz: int = 50

    @property
    def id(self):
        return "_".join(map(str, asdict(self).values()))

    @property
    def region(self):
        if (self.mb <= 10 and self.gb_s == 1 and self.penalty <= 10
                and self.mb * self.dynamic * self.update_hz <= 30 and self.dirty in DIRTY):
            return "source_anchored_scenario"
        return "sensitivity"


STATES = (2.3, 10, 50, 200)
DYNAMIC = (0.041, 0.2)
BW = (1, 10, 25)
OVERHEAD = (2, 5, 10)
FPS = (60, 90, 120)
BUDGET = (10, 15, 20)
LOAD = (0.7, 0.9, 1.1)
RIVALS = (1, 4)
LIMIT = (50, 100, 200)
PENALTY = (0, 2, 5, 10, 20)
DIRTY = ("uniform", "burst")
TRIGGERS = tuple((trigger, x, limit) for trigger, costs in (("maintenance", (0,)), ("mobility", PENALTY))
                 for x, limit in product(costs, LIMIT))


def full_grid():
    for v in product(STATES, DYNAMIC, BW, OVERHEAD, FPS, BUDGET, LOAD, RIVALS, TRIGGERS, DIRTY):
        yield Cell(*v[:8], *v[8], v[9])


def local_grid():
    # A reproducible fraction of the Cartesian design, plus source-anchored pairs.
    for j, (state, dirty, trigger, bw) in enumerate(product(STATES, DIRTY, TRIGGERS, BW)):
        for shift in (0, 1):
            trigger_type, x, limit = trigger
            yield Cell(state, DYNAMIC[(j + shift) % 2], bw, OVERHEAD[(j // 3 + shift) % 3],
                       FPS[(j // 2 + shift) % 3], BUDGET[(j + shift) % 3], LOAD[(j // 4 + shift) % 3],
                       RIVALS[(j // 7 + shift) % 2], trigger_type, x, limit, dirty)
    for f, ratio, trigger, dirty in product(FPS, DYNAMIC, TRIGGERS, DIRTY):
        trigger_type, x, limit = trigger
        yield Cell(2.3, ratio, 1, 5, f, 10 if f >= 90 else 15,
                   0.9, 4, trigger_type, x, limit, dirty)


def pilot_cells():
    base = Cell(2.3, 0.041, 1, 5, 90, 10, 0.9, 4, "maintenance", 0, 100, "burst")
    return [replace(base, mb=200, dynamic=.2, gb_s=1, overhead=10, fps=120, load=1.1,
                    trigger="mobility", penalty=20, limit=200),
            replace(base, mb=200, dynamic=.2, gb_s=25, overhead=10, fps=120, load=1.1,
                    trigger="mobility", penalty=5, limit=200),
            replace(base, trigger="mobility", penalty=5, limit=200),
            replace(base, fps=120, load=1.1, trigger="mobility", penalty=10, limit=200, dirty="wide")]


def mechanism_grid():
    # Cross one factor at a time between matched mobility, pre-copy and traffic cases.
    for mb, bw, overhead, fps, rates, (trigger, penalty), dirty in product(
            (2.3, 50), (1, 10), (2, 5, 10), (60, 90, 120), (50,),
            (("maintenance", 0), *(("mobility", x) for x in PENALTY)), DIRTY):
        yield Cell(mb, .041 if mb == 2.3 else .2, bw, overhead, fps, 10, .9, 1,
                   trigger, penalty, 50, dirty, rates)
    for hz, dirty, penalty in product((10, 25, 50, 100), ("uniform", "narrow", "burst", "wide"), PENALTY):
        yield Cell(2.3, .2, 1, 5, 90, 10, .9, 1, "mobility", penalty, 50, dirty, hz)
    for fps, overhead in product(FPS, (0, 1, 2, 5, 10, 15, 20, 30, 50)):
        yield Cell(2.3, .041, 25, overhead, fps, 10, .9, 1, "maintenance", 0, 50, "uniform", 0)


def scenario(cell, clock="release"):
    # Preserve M10 frame bytes/distribution at each profile while varying cadence.
    regime = REGIMES[0] if cell.fps == 60 else REGIMES[1]
    base = scenario_for(dict(regime=regime, generator="G3", competitors=cell.rivals,
                             axis=None, magnitude=None, clock=clock, harq=False))
    slot = base.radio.slot_ms
    end = base.traffic.cutover + slots(cell.limit + 200, slot) + 1
    traffic = replace(base.traffic, fps=cell.fps, deadline=slots(cell.budget, slot),
                      offered_stop=end + base.traffic.frame_jitter + 1,
                      competitor_stop=end + base.traffic.frame_jitter + 1)
    stop = traffic.offered_stop + max(traffic.deadline, traffic.rival_deadline) + max(
        traffic.path_a, traffic.path_b, traffic.competitor_path, slots(cell.penalty, slot)) + 2
    return replace(base, traffic=traffic, stop=stop, score_end=end)
