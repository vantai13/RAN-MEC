"""Slot replay. Service accounting is slot-local, with one aggregate TB per UE."""
from bisect import bisect_left
from collections import defaultdict, deque
from dataclasses import dataclass
from math import ceil
from statistics import median

import numpy as np

from nr import N_PRB, SLOT_MS, UL_PHASES, grant_table

SLO_MS = 100
SR_SLOTS = 10
K2 = 4
CONTROL_UPDATE = 4
FPS = {"AR": 30, "SS": 60}
BITRATE = {"AR": 8_000_000, "SS": 20_000_000}


@dataclass(frozen=True)
class Frame:
    id: int
    ue: int
    arrival: float
    size: int
    compute: float
    dl: float

    @property
    def end(self):
        return self.arrival + SLO_MS

    @property
    def eligible_slot(self):
        # The next UE SR opportunity and at least min K2 to PUSCH.
        return SR_SLOTS * ceil(self.arrival / (SR_SLOTS * SLOT_MS)) + K2


@dataclass
class Pending:
    frame: Frame
    left: int
    size: int
    transmitted: int = 0
    bytes_saved: int = 0
    downshift_signaled: bool = False
    dropped: bool = False
    met: bool = False


def video_frames(app, ue_count, duration, proc, dl, rng):
    frames = []
    for ue in range(ue_count):
        phase = rng.uniform(0, 1000 / FPS[app])
        for seq, arrival in enumerate(np.arange(phase, duration, 1000 / FPS[app])):
            # Preserve mean bitrate despite indivisible bytes.
            mean_bytes = BITRATE[app] / (8 * FPS[app])
            size = round((seq + 1) * mean_bytes) - round(seq * mean_bytes)
            frames.append(Frame(len(frames), ue, float(arrival), size,
                                float(rng.choice(proc)), float(rng.choice(dl))))
    return sorted(frames, key=lambda f: (f.arrival, f.ue))


def mean_history(values, history, slots):
    # End at the grant decision (K2 slots before the PUSCH).
    totals = np.vstack((np.zeros(values.shape[0]), np.cumsum(values.T, axis=0)))
    end = np.arange(history - K2 + 1, values.shape[1] - K2 + 1)
    start = np.maximum(0, end - slots)
    return (totals[end] - totals[start]) / (end - start)[:, None]


def smec_score(budget, preserve_expired):
    if budget < 0:
        return 1e8 - budget if preserve_expired else 0.0
    return 1.0 / ((budget / 1000) ** 2 + 1e-8)


def deadline_prefix(active, cost, cutoff, slot):
    """Return the first infeasible EDF prefix with a TDD-aware PRB-time budget."""
    prefix = []
    demand = 0.0
    for request in sorted(active, key=lambda entry: (cutoff(entry), entry.frame.id)):
        prefix.append(request)
        demand += cost(request)
        last_slot = int(np.floor(cutoff(request) / SLOT_MS)) - 1
        # In each complete period phases 7/8/9 are usable.
        def ul_before(t):
            periods, phase = divmod(t, 10)
            return periods * len(UL_PHASES) + sum(item < phase for item in UL_PHASES)
        available = max(0, ul_before(last_slot + 1) - ul_before(slot)) * N_PRB
        if demand > available:
            return prefix
    return []


def reduce_size(request):
    # Current partially sent/encoded frames cannot change representation.
    reduction = request.frame.size // 2
    request.left -= reduction
    request.size -= reduction
    request.bytes_saved = reduction


def replay(policy, frames, channel, history, ue_count, initial_compute, layers=1,
           w=20, session_t=1000, theta=4, k=1, keep_raw=False):
    table = np.array(grant_table(layers))
    be_count = channel.shape[0] - ue_count
    horizon = channel.shape[1] - history
    pending = [deque() for _ in range(ue_count)]
    downs = [0] * ue_count
    processed = [deque(maxlen=10) for _ in range(ue_count)]
    responses = []
    avg = np.zeros(ue_count + be_count)
    latest_scores = np.zeros(ue_count)
    requests = {frame.id: Pending(frame, frame.size, frame.size) for frame in frames}
    by_arrival = iter(frames)
    next_frame = next(by_arrival, None)
    current_mcs = channel[:, history:].T
    # PF observes the MCS available at the grant decision (K2 slots earlier).
    observed_mcs = channel[:, history - K2:-K2].T
    rates = table[channel, N_PRB]
    rate_budget = mean_history(rates, history, round(w / SLOT_MS))
    session_mcs = mean_history(channel, history, round(session_t / SLOT_MS))
    grants = defaultdict(int)
    be_prbs = 0
    sample_count = 0
    for slot in range(horizon):
        now_ms = SLOT_MS * slot
        avg_bytes = np.zeros_like(avg)
        while next_frame is not None and next_frame.arrival <= now_ms:
            request = requests[next_frame.id]
            ue = next_frame.ue
            if policy == "P6" and downs[ue] > 0:
                reduce_size(request)
                downs[ue] -= 1
            pending[ue].append(request)
            next_frame = next(by_arrival, None)
        # Processing samples become visible at completion, in time order.
        while responses and responses[0][0] <= now_ms:
            _, ue, value = responses.pop(0)
            processed[ue].append(value)
        if slot % CONTROL_UPDATE == 0:
            update_times = [
                reqs[0].frame.end - now_ms
                if reqs and reqs[0].frame.eligible_slot <= slot else None
                for reqs in pending
            ]
            latest_scores[:] = [
                smec_score(budget, policy == "P1") if budget is not None else 0.0
                for budget in update_times
            ]
        if slot % 10 not in UL_PHASES:
            continue

        eligible = [[r for r in queue if r.frame.eligible_slot <= slot] for queue in pending]
        compute_est = [median(samples) if samples else initial_compute for samples in processed]
        bytes_full_slot = rate_budget[slot]
        if policy == "P3":
            for ue, queue in enumerate(eligible):
                for request in queue:
                    est_ms = request.left / max(bytes_full_slot[ue], 1) * 5 / 3
                    if request.frame.end - now_ms < est_ms + compute_est[ue]:
                        request.dropped = True
        if policy == "P4":
            for ue, queue in enumerate(pending):
                if session_mcs[slot, ue] < theta:
                    for request in queue:
                        request.dropped = True
        if policy in ("P5", "P6"):
            active = [request for queue in eligible for request in queue]
            def cost(request):
                return request.left * N_PRB / max(bytes_full_slot[request.frame.ue], 1)

            def cutoff(request):
                return request.frame.end - compute_est[request.frame.ue]

            while prefix := deadline_prefix(active, cost, cutoff, slot):
                largest = max(prefix, key=lambda request: (cost(request), -request.frame.id))
                ue = largest.frame.ue
                if policy == "P6" and not largest.downshift_signaled:
                    # The already encoded frame stays at its current size.
                    # Signal a lower representation only for future arrivals.
                    downs[ue] = max(downs[ue], k)
                    largest.downshift_signaled = True
                largest.dropped = policy == "P5"
                active.remove(largest)

        for ue, queue in enumerate(pending):
            pending[ue] = deque(request for request in queue if not request.dropped)
        candidates = [ue for ue, queue in enumerate(pending)
                      if queue and queue[0].frame.eligible_slot <= slot]
        candidates.extend(range(ue_count, ue_count + be_count))
        observed = observed_mcs[slot]
        actual = current_mcs[slot]
        nr_bytes = table[observed, N_PRB]
        pf = [nr_bytes[ue] / (avg[ue] ** 2) if avg[ue] else float("inf")
              for ue in range(len(avg))]

        def ordering(ue):
            if ue >= ue_count:
                return False, pf[ue], -ue
            first = pending[ue][0]
            sr_pending = (
                first.transmitted == 0 and slot - first.frame.eligible_slot < 3
            )
            score = latest_scores[ue]
            use_deadline = policy != "P0" and score > 0
            return sr_pending, score if use_deadline else pf[ue], -ue

        room = N_PRB
        for ue in sorted(candidates, key=ordering, reverse=True):
            if room == 0:
                break
            if ue >= ue_count:
                be_prbs += room
                avg_bytes[ue] += table[actual[ue], room]
                break
            ready = [r for r in pending[ue] if r.frame.eligible_slot <= slot]
            target = sum(request.left for request in ready)
            prbs = min(room, bisect_left(table[observed[ue]], target))
            usable = min(table[observed[ue], prbs], table[actual[ue], prbs])
            room -= prbs
            avg_bytes[ue] += usable
            bytes_to_assign = int(usable)
            previous_prb = 0
            for request in ready:
                amount = min(request.left, bytes_to_assign)
                request.left -= amount
                request.transmitted += amount
                bytes_to_assign -= amount
                # Sequential accounting; all padding goes to the last served frame.
                boundary = prbs if bytes_to_assign == 0 or request is ready[-1] else max(
                    previous_prb, (prbs * (int(usable) - bytes_to_assign)) // int(usable)
                )
                grants[request.frame.id] += boundary - previous_prb
                previous_prb = boundary
                if request.left == 0:
                    assert pending[ue].popleft() is request
                    ul_end = now_ms + SLOT_MS
                    if ul_end + request.frame.dl <= request.frame.end:
                        completion = ul_end + request.frame.compute
                        responses.append((completion, ue, request.frame.compute))
                        responses.sort()
                        request.met = completion + request.frame.dl <= request.frame.end
                if bytes_to_assign == 0:
                    break
        alpha = 1 / min(sample_count + 1, 100)
        avg += alpha * (avg_bytes - avg)
        sample_count += 1

    per_ue = []
    for ue in range(ue_count):
        items = [r for r in requests.values() if r.frame.ue == ue]
        per_ue.append((sum(r.met for r in items), len(items)))
    shares = [met / count for met, count in per_ue if count]
    denom = len(shares) * sum(value ** 2 for value in shares)
    miss_prbs = sum(grants[r.frame.id] for r in requests.values() if not r.met)
    return {
        "met": sum(r.met for r in requests.values()),
        "frames": len(requests),
        "per_ue": per_ue,
        "jain": sum(shares) ** 2 / denom if denom else None,
        "miss_prbs": miss_prbs,
        "lc_prbs": sum(grants.values()),
        "be_prbs": be_prbs,
        "dropped": sum(r.dropped for r in requests.values()),
        "downshifted": sum(r.bytes_saved > 0 for r in requests.values()),
        "downshifted_met": sum(r.bytes_saved > 0 and r.met for r in requests.values()),
        "saved_bytes": sum(r.bytes_saved for r in requests.values()),
        **({"requests": [{"id": r.frame.id, "ue": r.frame.ue, "met": r.met,
                          "dropped": r.dropped, "prbs": grants[r.frame.id],
                          "bytes_saved": r.bytes_saved} for r in requests.values()]}
           if keep_raw else {}),
    }
