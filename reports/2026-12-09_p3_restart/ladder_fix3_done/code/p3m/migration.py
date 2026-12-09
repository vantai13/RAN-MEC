"""R1A state migration, causal controller decisions and stop-and-copy plans."""

from dataclasses import dataclass, replace
from math import ceil


def slots(ms, slot_ms):
    return ceil(ms / slot_ms - 1e-9)


@dataclass(frozen=True)
class StateMigration:
    mb: float
    dynamic: float
    dirty_mb_s: float
    gb_s: float
    overhead_ms: float
    burst_ms: float = 0

    @property
    def mb_ms(self):
        return self.gb_s / 8

    def blocking_ms(self, residual_mb):
        return self.overhead_ms + residual_mb / self.mb_ms

    def __post_init__(self):
        if (self.mb <= 0 or self.gb_s <= 0 or not 0 <= self.dynamic <= 1
                or min(self.dirty_mb_s, self.overhead_ms, self.burst_ms) < 0):
            raise ValueError("Invalid migration parameters")


@dataclass(frozen=True)
class MigrationPlan:
    trigger: int
    commit: int
    downtime: int
    penalty: int = 0
    overlap: int = 0
    fallback: int = 0
    predicted_downtime: int = 0
    minimum_air: int = 1


@dataclass(frozen=True)
class CopyTimeline:
    residual: tuple
    estimate: tuple
    completed: tuple
    released: tuple
    first_complete: int


def timeline(model, trigger, end, releases, slot_ms, fps, round_overhead=0):
    """Each completed round installs the snapshot taken at that round's start."""
    horizon = end - trigger
    period_ms = 1000 / fps
    width = slots(model.burst_ms, slot_ms)
    writes = [0] * (horizon + width + 2)
    seen = set(releases)
    if width:
        for release in releases:
            start = release - trigger
            if start < horizon and start + width > 0:
                writes[max(0, start)] += 1
                writes[min(horizon, start + width)] -= 1
    max_dirty = model.dynamic * model.mb
    nominal = model.dirty_mb_s * slot_ms / 1000
    first_complete = slots(model.mb / model.mb_ms, slot_ms) + round_overhead
    prefix = [0.0]
    round_start, round_end, snapshot, active, ema = 0, first_complete, None, 0, 0.0
    residual, estimate, completed, released = [], [], [], []
    rounds = 0
    for i in range(horizon + 1):
        if i == round_end:
            snapshot = round_start
            rounds += 1
            volume = min(max_dirty, prefix[i] - prefix[snapshot])
            # An idle sender checks for writes at the next telemetry tick.
            round_start = i
            round_end = i + max(1, slots(volume / model.mb_ms, slot_ms) + round_overhead)
        residual.append(model.mb if snapshot is None else min(max_dirty, prefix[i] - prefix[snapshot]))
        estimate.append(model.mb if snapshot is None else min(max_dirty, ema * (i - snapshot)))
        completed.append(rounds)
        released.append(trigger + i in seen)
        active += writes[i]
        written = nominal if not width else nominal * period_ms / (width * slot_ms) * active
        prefix.append(prefix[-1] + written)
        ema = 0.5 * ema + 0.5 * written
    return CopyTimeline(tuple(residual), tuple(estimate), tuple(completed), tuple(released), first_complete)


GRIDS = {
    "B0": [()],
    "B1": [(threshold, rounds) for threshold in (0.5, 2, 5) for rounds in (1, 3)],
    "B2": [(wait,) for wait in (0, 5, 12.5, 25, 50, 100, 200)],
    "B3": [(margin,) for margin in (0, 0.5, 1, 2, 4, 8)],
    "M1": [(margin,) for margin in (0, 0.5, 1, 2, 4, 8)],
    "M2": [(threshold, cap) for threshold in (0.5, 2, 5) for cap in (25, 100)],
    "M3": [(margin, threshold, cap) for margin, threshold, cap in
           ((0, 0.5, 100), (0, 2, 25), (0.5, 2, 100), (1, 5, 25), (2, 5, 100), (4, 0.5, 25))],
    "M4": [(margin, threshold, cap, fallback) for margin, threshold, cap, fallback in
           ((0, 0.5, 100, 2), (0, 2, 25, 4), (0.5, 2, 100, 8),
            (1, 5, 25, 2), (2, 5, 100, 4), (4, 0.5, 25, 8))],
}


def plan_at(model, copy, trigger, i, slot_ms, penalty, minimum_air):
    blocking = slots(model.blocking_ms(copy.residual[i]), slot_ms)
    forecast = slots(model.blocking_ms(copy.estimate[i]), slot_ms)
    return MigrationPlan(trigger, trigger + i, blocking, penalty,
                         predicted_downtime=forecast, minimum_air=minimum_air)


def decide(name, params, model, copy, traffic, slot_ms, penalty, minimum_air, pretrigger_release):
    """Choose online from release/dirty observations and the hard deadline."""
    trigger = traffic.cutover
    maximum = len(copy.residual) - 1
    if name == "B0":
        chosen = 0
    elif name == "B2":
        chosen = min(maximum, slots(params[0], slot_ms))
    elif name == "B1":
        threshold_ms, rounds = params
        chosen = next((i for i, count in enumerate(copy.completed)
                       if count and (count >= rounds or
                                     copy.residual[i] <= threshold_ms * model.mb_ms)), maximum)
    elif name == "B3":
        start = copy.first_complete
        # Source serves until a target finishing snapshot plus warm-up can take over.
        # The target then consumes the input stream in parallel with the source.
        ready = next((i for i in range(start, maximum + 1)
                      if i - start >= slots(model.overhead_ms + params[0]
                                            + copy.residual[i] / model.mb_ms, slot_ms)), maximum + 1)
        for i in range(ready, maximum + 1):
            if copy.released[i]:
                return MigrationPlan(trigger, trigger + i, 0, penalty, overlap=i - start)
        chosen = maximum
    else:
        alignment = name != "M2"
        gating = name != "M1"
        margin = params[0] if alignment else 0
        threshold, cap = params[int(alignment):int(alignment) + 2] if gating else (0, 0)
        limit = min(maximum, slots(cap, slot_ms)) if gating else maximum
        period = 1000 / (traffic.fps * slot_ms)
        latest_release = pretrigger_release
        # If the old route cannot meet even solo service, waiting for the
        # first installed snapshot is the largest useful preparation window.
        if gating and traffic.path_a + penalty + minimum_air > traffic.deadline:
            limit = min(limit, copy.first_complete)
        chosen = limit
        for i in range(limit):
            observed = copy.released[i]
            if gating and (not copy.completed[i] or copy.estimate[i] > threshold * model.mb_ms):
                if observed:
                    latest_release = trigger + i
                continue
            if alignment:
                just_after_release = latest_release == trigger + i - 1
                latest_departure = latest_release + period + traffic.deadline - minimum_air - traffic.path_b
                predicted_end = (trigger + i + slots(model.blocking_ms(copy.estimate[i]) + margin, slot_ms))
                if observed:
                    latest_departure = min(latest_departure,
                                           trigger+i+traffic.deadline-minimum_air-traffic.path_b)
                if not just_after_release or predicted_end > latest_departure:
                    if observed:
                        latest_release = trigger + i
                    continue
            chosen = i
            break
    plan = plan_at(model, copy, trigger, chosen, slot_ms, penalty, minimum_air)
    if name == "B3":
        plan = replace(plan, overlap=max(0, chosen - copy.first_complete))
    if name == "M4":
        reserve = slots(params[3], slot_ms)
        plan = replace(plan, fallback=reserve, overlap=reserve)
    return plan


def edgewarp_calibration(size_mb, dynamic_fraction, reactive_ms, presync_ms):
    """Fit an effective rate and intercept from paired table means."""
    rate = size_mb * (1 - dynamic_fraction) / (reactive_ms - presync_ms)
    return StateMigration(size_mb, dynamic_fraction, 0, 8 * rate, presync_ms - dynamic_fraction * size_mb / rate)
