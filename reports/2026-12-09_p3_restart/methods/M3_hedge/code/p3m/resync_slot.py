"""Checkpoint, shared-link input forwarding and replay on the ladder slot clock."""

from dataclasses import dataclass, replace
from functools import lru_cache

import numpy as np

from p3m.migration import slots
from p3m.mobility import MEASURE_MS, SLOT_MS, Plan, route_radio


REPLAY_MULTIPLIERS = (1.5, 3, 10)
# Scheuer et al., p. 21054, Deepface bars for Checkpoint and Restore.
MEASURED_PHASE_MS = (180, 170)
PREDICTION_MS = 13_000
HISTORY_MS = 2_000
TRIGGER_DB = 2.5
TRIGGER_MS = 500
CANCEL_DB = -6.0
CANCEL_MS = 3_000


@dataclass(frozen=True)
class ResyncTrace:
    replay_multiplier: float
    input_scale: float
    input_rate: float
    replay_rate: float
    source_start: int
    checkpoint_end: int
    archive_start: int
    archive_end: int
    restore_end: int
    ready_at: int | None
    drain_at: int | None
    input_stop: int
    input_items: int
    input_bytes: float
    replayed_items: int
    replay_work: float
    archive_mb: float
    replay_mb: float
    wrong_archive_mb: float
    wrong_replay_mb: float
    aborted_at: int | None
    complete: bool
    steady_state_supported: bool


@dataclass(frozen=True)
class Attempt:
    start: int
    checkpoint_end: int
    archive_start: int
    archive_end: int
    restore_end: int
    archive_mb: float
    mb_per_slot: float
    input_rate: float
    replay_rate: float
    release: tuple
    payload: tuple
    forwarding_start: tuple
    replay_start: tuple
    replay_end: tuple

    def input_transfers(self, until):
        """FIFO spans retain partial bytes at an abort or observation boundary."""
        transfers = []
        for start, mb in zip(self.forwarding_start, self.payload, strict=True):
            if start >= until:
                break
            finish = min(until, start + mb / self.mb_per_slot)
            sent = min(mb, (finish - start) * self.mb_per_slot)
            if sent > 0:
                transfers.append((start, finish, sent * 1_000_000))
        return tuple(transfers)

    def progress(self, until):
        """Half-open accounting at a stop boundary, including partial work."""
        archive = min(self.archive_mb, max(0, until - self.archive_start) * self.mb_per_slot)
        replay_mb = sum(min(size, max(0, until - start) * self.mb_per_slot)
                        for size, start in zip(self.payload, self.forwarding_start, strict=True))
        items = sum(end <= until for end in self.replay_end)
        work = items
        if items < len(self.replay_start) and self.replay_rate != float("inf"):
            work += min(1., max(0., until - self.replay_start[items])
                        * self.replay_rate * SLOT_MS / 1000)
        return archive, replay_mb, items, work

    def first_ready(self, until):
        boundary = self.restore_end
        for release, replay_end in zip(self.release, self.replay_end, strict=True):
            if boundary <= release:
                break
            boundary = replay_end
        return boundary if boundary <= until else None

    @property
    def drain_at(self):
        return self.replay_end[-1] if self.replay_end else self.restore_end


def attempt(model, start, inputs, input_rate, replay_multiplier, *,
            source_setup_ms=0, create_ms=0, phase_ms=None):
    """Compute the same FIFO completions as per-slot service with fractional carry."""
    if input_rate < 0 or replay_multiplier <= 0 or (inputs and input_rate == 0):
        raise ValueError("Invalid ReSync input or replay rate")
    overhead = slots(model.overhead_ms, SLOT_MS)
    creation, installation = (overhead // 2, overhead - overhead // 2) if phase_ms is None else (
        slots(ms, SLOT_MS) for ms in phase_ms)
    checkpoint_end = start + creation
    archive_start = max(checkpoint_end + slots(source_setup_ms, SLOT_MS),
                        start + slots(create_ms, SLOT_MS))
    archive_end = archive_start + slots(model.mb / model.mb_ms, SLOT_MS)
    restore_end = archive_end + installation
    mb_per_slot = float(model.mb_ms * SLOT_MS)
    replay_rate = input_rate * replay_multiplier if input_rate else 0.
    work_per_slot = replay_rate * SLOT_MS / 1000
    forward_cursor, replay_cursor = float(archive_end), float(restore_end)
    releases, payloads, forwarding, replaying, replayed = [], [], [], [], []
    for release, size_bytes in inputs:
        # Input during checkpoint is held at the source and is outside the snapshot.
        payload = size_bytes / 1_000_000
        forward_start = max(forward_cursor, release, checkpoint_end)
        forward_cursor = forward_start + payload / mb_per_slot
        received = slots(forward_cursor * SLOT_MS, SLOT_MS)
        replay_start = max(replay_cursor, received)
        replay_cursor = replay_start + 1 / work_per_slot
        releases.append(release)
        payloads.append(payload)
        forwarding.append(forward_start)
        replaying.append(replay_start)
        replayed.append(slots(replay_cursor * SLOT_MS, SLOT_MS))
    return Attempt(start, checkpoint_end, archive_start, archive_end, restore_end, model.mb,
                   mb_per_slot, input_rate, replay_rate, tuple(releases), tuple(payloads),
                   tuple(forwarding), tuple(replaying), tuple(replayed))


def trace(attempt_, input_stop, end, multiplier, scale, aborted_at=None):
    a = attempt_
    archive, forwarded, items, work = a.progress(end)
    # Cancellation can truncate the input prefix. The checkpoint never changes release time.
    count = sum(release < input_stop for release in a.release)
    payload = a.payload[:count]
    peak_mb_per_s = a.input_rate * max(payload, default=0.)
    return ResyncTrace(multiplier, scale, a.input_rate, a.replay_rate, a.start,
                       a.checkpoint_end, a.archive_start, a.archive_end, a.restore_end,
                       a.first_ready(input_stop), a.drain_at if aborted_at is None else None,
                       input_stop, len(payload), sum(payload) * 1_000_000, items, work,
                       archive if aborted_at is None else 0., forwarded if aborted_at is None else 0.,
                       archive if aborted_at is not None else 0.,
                       forwarded if aborted_at is not None else 0., aborted_at,
                       aborted_at is None and a.drain_at <= end,
                       a.input_rate == 0 or (a.replay_rate > a.input_rate
                                             and a.mb_per_slot * 1000 / SLOT_MS > peak_mb_per_s))


def sustained(values, report_slots, start, stop, hold):
    """First sampled completion of a timer that resets on a failed condition."""
    entered = None
    for index in range(np.searchsorted(report_slots, start), np.searchsorted(report_slots, stop)):
        tick = int(report_slots[index])
        if not values[index]:
            entered = None
            continue
        if entered is None:
            entered = tick
        if tick - entered >= hold:
            return tick
    return None


def projected_delta(delta, history, horizon):
    """Causal trailing OLS of target-minus-source RSRP, in measurement ticks."""
    estimate = np.full(len(delta), -np.inf)
    for width in range(2, min(len(delta), history) + 1):
        x = np.arange(width) - (width - 1) / 2
        weights = (1 / width) + x * ((width - 1) / 2 + horizon) / (x @ x)
        if width == history:
            estimate[width - 1:] = np.correlate(delta, weights, mode="valid")
        else:
            estimate[width - 1] = delta[:width] @ weights
    return estimate


@lru_cache(maxsize=256)
def coordinator_trace(env, speed, rivals, los, seed):
    _, delta, route_anchor, _ = route_radio(env, speed, rivals, los, seed)
    history = HISTORY_MS // MEASURE_MS + 1
    forecast = projected_delta(delta, history, PREDICTION_MS / MEASURE_MS)
    ticks = (np.arange(len(delta)) - route_anchor) * slots(MEASURE_MS, SLOT_MS)
    return ticks, forecast > TRIGGER_DB, delta < CANCEL_DB


def make_plan(ep, radio, reason, multiplier, cold_plan, *, hint, hint_correct,
              coordinator=False, input_scale=1., phase_ms=None):
    """Route the source watermark to the candidate, then turn over service at HO."""
    ho, resume, rlf, target_out, target_back = radio
    if coordinator:
        cell = ep.cell
        ticks, triggers, cancels = coordinator_trace(cell.env, cell.speed, cell.rivals, cell.los, ep.seed)
        ticks = ticks + ep.anchor
        trigger = sustained(triggers, ticks, int(ticks[0]), ho, slots(TRIGGER_MS, SLOT_MS))
    else:
        trigger = hint if hint is not None and hint < ho else None
    start = trigger if trigger is not None else ho
    cutoff = min(ho, ep.stop)
    inputs = [(int(release), int(size) * input_scale) for release, size in zip(ep.releases, ep.sizes, strict=True)
              if start <= release < cutoff]
    a = attempt(ep.model, start, inputs, ep.cell.fps, multiplier, phase_ms=phase_ms)
    freeze = (start, a.checkpoint_end)
    ready = a.first_ready(cutoff)
    aborted = None
    if coordinator and ready is not None:
        aborted = sustained(cancels, ticks, ready, cutoff, slots(CANCEL_MS, SLOT_MS))
    elif not coordinator and trigger is not None and ho < ep.stop and not hint_correct:
        aborted = ho
    if aborted is not None:
        observed = trace(a, aborted, aborted, multiplier, input_scale, aborted)
        wasted = observed.wrong_archive_mb + observed.wrong_replay_mb
        fallback = cold_plan()
        # Target identification cannot interrupt an ongoing atomic checkpoint.
        wait = max(0, a.checkpoint_end - ho)
        discarded = ((a.archive_start, observed.wrong_archive_mb, ep.model.mb_ms),) if observed.wrong_archive_mb else ()
        transfers = (*discarded, *((t + wait, mb, rate) for t, mb, rate in fallback.state_transfers))
        observed = replace(observed, archive_mb=fallback.copied_mb,
                           complete=fallback.end_break + wait <= ep.stop)
        path = "coord_cancel_l1" if coordinator else "wrong_hint_l1"
        return replace(fallback, copy_start=start, end_break=fallback.end_break + wait,
                       copied_mb=fallback.copied_mb + wasted, wrong_mb=wasted,
                       early_freeze=freeze, reason=f"{reason}|{path}", resync=observed,
                       state_transfers=transfers, input_transfers=a.input_transfers(aborted))

    end = max(ho, a.drain_at) if ho < ep.stop else ep.stop
    until = min(end, ep.stop)
    observed = trace(a, cutoff, until, multiplier, input_scale)
    path = ("coord" if coordinator else "shared_hint") if trigger is not None else "reactive"
    archive = ((a.archive_start, observed.archive_mb, ep.model.mb_ms),) if observed.archive_mb else ()
    return Plan(ho, resume, start, ho, end, copied_mb=observed.archive_mb + observed.replay_mb,
                rlf=rlf, target_out=target_out, target_back=target_back, reason=f"{reason}|{path}",
                early_freeze=freeze, resync=observed, hint_slot=trigger,
                state_transfers=archive, input_transfers=a.input_transfers(until))
