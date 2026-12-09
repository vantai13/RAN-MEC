"""Slot serialization on the ladder's shared inter-edge link."""

from math import floor

import numpy as np

from p3m.migration import slots
from p3m.mobility import SLOT_MS


def state_reservations(plan, capacity, stop):
    reserved = np.zeros(stop, dtype=np.int64)
    for start, mb, mb_ms in plan.state_transfers:
        size = round(mb * 1_000_000)
        rate = mb_ms * SLOT_MS * 1_000_000
        first = max(0, -start)
        length = min(slots(mb / mb_ms, SLOT_MS), stop - start)
        if length > first:
            cumulative = np.rint(np.minimum(size, np.arange(first, length + 1) * rate)).astype(np.int64)
            reserved[start + first:start + length] += np.diff(cumulative)
    if np.any(reserved > capacity):
        raise AssertionError("State transfers exceed physical link capacity")
    return reserved


def path_inputs(ep, plan, legacy_route=False):
    """Charge a crossing if the nominal receiving radio differs from the edge."""
    departures = ep.edge_departures(plan.commit, plan.end_break, plan.early_freeze)
    target = ep.releases >= plan.commit
    base = departures + np.where(target, ep.traffic.path_b, ep.traffic.path_a)
    radio_clock = departures if legacy_route else base
    remote = ((radio_clock >= plan.ho) != target) & (departures < ep.stop)
    return departures, base, remote


def input_reservations(plan, stop):
    """Serialize the ReSync FIFO at its effective rate with fractional slot carry."""
    reserved = np.zeros(stop, dtype=np.int64)
    for start, finish, size in plan.input_transfers:
        first, end = max(0, floor(start)), min(stop, slots(finish, 1))
        if end <= first or size <= 0:
            continue
        progress = np.clip((np.arange(first, end + 1) - start) / (finish - start), 0, 1)
        reserved[first:end] += np.diff(np.rint(size * progress).astype(np.int64))
    return reserved


def arrivals(ep, plan, fifo_bytes=0, share_state=True, measure=False, legacy_route=False):
    """Serve state, then ReSync input, carried handover FIFO, and remote payload.

    The migration stream has priority so archive and input receipt times stay
    valid when lower-priority traffic is added. Input spans start after archive.
    The handover FIFO joins at HO, leaving all slots before HO unaffected.
    """
    departures, arrival, remote = path_inputs(ep, plan, legacy_route)
    remote = np.flatnonzero(remote)
    capacity = round(ep.cell.bw * SLOT_MS * 125_000)
    state = state_reservations(plan, capacity, ep.stop) if share_state or measure else None
    spare = capacity - state if share_state else np.full(ep.stop, capacity, dtype=np.int64)
    if plan.input_transfers:
        spare -= input_reservations(plan, ep.stop)
        if np.any(spare < 0):
            raise AssertionError("Migration stream exceeds physical link capacity")
    fifo_ready = plan.ho
    if fifo_bytes:
        prefix = np.cumsum(spare[plan.ho:])
        length = int(np.searchsorted(prefix, fifo_bytes))
        last = min(plan.ho + length, ep.stop)
        spare[plan.ho:last] = 0
        if last < ep.stop:
            spare[last] -= fifo_bytes - (int(prefix[length - 1]) if length else 0)
        fifo_ready = min(last + 1, ep.stop)

    prefix = np.r_[0, np.cumsum(spare)]
    tail = 0
    remote_ready = []
    for i in remote:
        tail = max(tail, int(prefix[departures[i]])) + int(ep.sizes[i])
        done = min(int(np.searchsorted(prefix, tail)), ep.stop)
        remote_ready.append(done)
        arrival[i] += (done - departures[i]) + slots(ep.cell.cross, SLOT_MS)

    stats = None
    if measure:
        stats = {"state_active_slots": int(np.count_nonzero(state)), "capacity_bytes_slot": capacity}
        pending = []
        for kind, starts, ends, sizes in (
            ("payload", departures[remote], remote_ready, ep.sizes[remote]),
            ("fifo", [plan.ho], [fifo_ready], [fifo_bytes]),
        ):
            active = np.cumsum(_pending(ep.stop, starts, ends, sizes))[:-1][state > 0]
            pending.append(active)
            stats[f"{kind}_peak_bytes"] = int(active.max(initial=0))
            stats[f"{kind}_byte_slots"] = int(active.sum())
        stats["combined_peak_bytes"] = int(sum(pending).max(initial=0))
    return arrival, fifo_ready, stats


def _pending(stop, starts, ends, sizes):
    pending = np.zeros(stop + 1, dtype=np.int64)
    np.add.at(pending, starts, sizes)
    np.add.at(pending, ends, -np.asarray(sizes, dtype=np.int64))
    return pending


def iterative_transfers(ep, start, stop, overhead=0):
    """Full and partial background copies, with optional checkpoint processing."""
    copy, sent = ep.copy(start, overhead) if overhead else ep.copy(start)
    elapsed = stop - start
    if elapsed <= 0:
        return ()
    installs = np.flatnonzero(np.diff(copy.completed[:elapsed + 1]) > 0) + 1
    boundaries = (0, *installs, elapsed)
    return tuple((start + int(a) + overhead // 2, float(sent[b] - sent[a]), ep.model.mb_ms)
                 for a, b in zip(boundaries[:-1], boundaries[1:], strict=True) if sent[b] > sent[a])
