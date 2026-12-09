"""Slot serialization on the ladder's shared inter-edge link."""

from heapq import heappop, heappush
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
    """Send to the serving site when the frame leaves the edge."""
    departures = ep.edge_departures(plan.commit, plan.end_break, plan.early_freeze)
    target = ep.releases >= plan.commit
    base = departures + np.where(target, ep.traffic.path_b, ep.traffic.path_a)
    remote = ((departures >= plan.ho) != target) & (departures < ep.stop)
    return departures, base, remote


def optimistic_arrivals(departures, base, remote, ho, cross):
    first = base + remote * cross
    forward = (departures < ho) & (first >= ho)
    return first + forward * cross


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


def arrivals(ep, plan, fifo_bytes=0, share_state=True, measure=False, legacy_route=False, *, details=False, v4_route=False, observe=()):
    """Serve state, then ReSync input, carried handover FIFO, and remote payload.

    The migration stream has priority so archive and input receipt times stay
    valid when lower-priority traffic is added. Input spans start after archive.
    The handover FIFO joins at HO, leaving all slots before HO unaffected.
    """
    departures, base, remote_mask = path_inputs(ep, plan)
    if v4_route:
        remote_mask = ((base >= plan.ho) != (ep.releases >= plan.commit)) & (departures < ep.stop)
    remote = np.flatnonzero(remote_mask)
    arrival = base.copy()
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
    cross = slots(ep.cell.cross, SLOT_MS)
    hops = np.zeros(len(base), dtype=np.int8)
    pending = []
    events = [(int(departures[i]), int(i), False) for i in remote]
    if not (legacy_route or v4_route):
        for i in np.flatnonzero((~remote_mask) & (departures < plan.ho)
                               & (base >= plan.ho) & (base < ep.stop)):
            events.append((int(base[i]), int(i), True))
    events.sort()
    while events:
        start, i, forwarded = heappop(events)
        previous = max(tail, int(prefix[start]))
        tail = previous + int(ep.sizes[i])
        done = min(int(np.searchsorted(prefix, tail)), ep.stop)
        hops[i] += 1
        if measure or observe:
            pending.append((start, done, int(ep.sizes[i]), previous, tail))
        arrival[i] = done + cross + (0 if forwarded else int(base[i] - departures[i]))
        if (not (legacy_route or v4_route or forwarded) and departures[i] < plan.ho
                and plan.ho <= arrival[i] < ep.stop):
            heappush(events, (int(arrival[i]), i, True))

    stats = {} if measure or observe else None
    if observe:
        stats["queue_bytes"] = {
            t: sum(max(0, work - max(before, int(prefix[t])))
                   for start, _, _, before, work in pending if start < t)
            for t in observe
        }
    if measure:
        stats.update(state_active_slots=int(np.count_nonzero(state)), capacity_bytes_slot=capacity)
        active_queues = []
        for kind, starts, ends, sizes in (
            ("payload", [p[0] for p in pending], [p[1] for p in pending], [p[2] for p in pending]),
            ("fifo", [plan.ho], [fifo_ready], [fifo_bytes]),
        ):
            active = np.cumsum(_pending(ep.stop, starts, ends, sizes))[:-1][state > 0]
            active_queues.append(active)
            stats[f"{kind}_peak_bytes"] = int(active.max(initial=0))
            stats[f"{kind}_byte_slots"] = int(active.sum())
        stats["combined_peak_bytes"] = int(sum(active_queues).max(initial=0))
    return (arrival, fifo_ready, stats, hops) if details else (arrival, fifo_ready, stats)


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
