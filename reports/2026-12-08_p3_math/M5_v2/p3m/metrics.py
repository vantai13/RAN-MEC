"""Scoring and paired-seed bootstrap."""

from collections import defaultdict
from dataclasses import replace
from heapq import heappop, heappush

import numpy as np

from .config import BOOTSTRAP_DRAWS, BOOTSTRAP_SEED

CLASSES = ("inherited", "new", "protected", "competitor", "cell")


def on_time(p, completions):
    return p.deadline is not None and completions.get(p.id, float("inf")) <= p.deadline


def share(n, d):
    return n / d if d else None


def counts(episode, result, *, legacy=False, packets=False):
    """Score each logical packet once and require every packet in a PDU set."""
    by_class = {key: [0, 0] for key in CLASSES}
    if legacy:
        units = {}
        for p in episode.packets:
            eligible = (321 <= p.release < 389 if p.kind == "competitor" else
                        p.kind in ("inherited", "new") and 321 <= p.release < 369)
            if eligible:
                units.setdefault((-1, p.logical), {}).setdefault(p.logical, []).append(p)
    else:
        units = episode.units
    for members in units.values():
        first = next(iter(members.values()))[0]
        groups = (first.kind, "protected", "cell") if first.ue == 0 else ("competitor", "cell")
        outcomes = [any(on_time(p, result.completed) for p in copies) for copies in members.values()]
        successes, offered = (sum(outcomes), len(outcomes)) if packets else (all(outcomes), 1)
        for group in groups:
            by_class[group][0] += successes
            by_class[group][1] += offered
    return by_class


def arrival_clock_score(episode, output):
    """Actual-ingress PDB sensitivity for an unchanged execution's edge action."""
    traffic = episode.scenario.traffic
    units = {}
    censored = 0
    for unit, members in episode.units.items():
        actual = {}
        for logical, copies in members.items():
            received = [p.arrival for p in copies if p.id not in episode.omitted]
            budget = traffic.deadline if copies[0].ue == 0 else traffic.rival_deadline or traffic.deadline
            deadline = min(received) + budget - 1 if received else copies[0].deadline
            actual[logical] = [replace(p, deadline=deadline) for p in copies]
        if max(p.deadline for copies in actual.values() for p in copies) >= episode.scenario.stop:
            censored += 1
        else:
            units[unit] = actual
    return dict(counts=counts(replace(episode, units=units), output), frames_right_censored=censored)


def optimistic_solo_possible(episode, usable, ue, oracle_rho):
    """Preemptive EDF feasibility under optimistic solo service and copy choice."""
    radio = episode.scenario.radio
    jobs = defaultdict(list)
    for copies in usable:
        start = min(p.arrival for p in copies)
        jobs[start].append((max(p.deadline for p in copies), min(p.size for p in copies)))
    first = min(jobs)
    last = max(deadline for bucket in jobs.values() for deadline, _ in bucket)
    fifo = []
    for t in range(first, last + 1):
        for job in jobs.get(t, ()):
            heappush(fifo, job)
        capacity = radio.prbs * (oracle_rho[t][ue] if oracle_rho is not None else
                                 radio.rho(episode.trace[t][ue], radio.symbols(t)))
        while fifo and capacity > 1e-7:
            deadline, size = heappop(fifo)
            used = min(capacity, size)
            if size - used > 1e-7:
                heappush(fifo, (deadline, size - used))
            capacity -= used
        if fifo and fifo[0][0] <= t:
            return False
    return True


def frame_losses(episode, result, oracle_rho=None, causes=None):
    """Loss diagnostics based on feasible ingress and optimistic solo service."""
    losses = []
    causes = {} if causes is None else causes
    for unit, members in episode.units.items():
        missed = [copies for copies in members.values()
                  if not any(on_time(p, result.completed) for p in copies)]
        if not missed:
            continue
        first = missed[0][0]
        if unit not in causes:
            admitted = [[p for p in copies if p.id not in episode.omitted] for copies in members.values()]
            usable = [[p for p in copies if p.arrival <= p.deadline] for copies in admitted]
            if any(not copies for copies in admitted):
                reason = "source-expiry"
            elif any(not copies for copies in usable):
                reason = "path-delay"
            elif not optimistic_solo_possible(episode, usable, first.ue, oracle_rho):
                reason = "solo-capacity"
            else:
                reason = "ran-queue-or-scheduling"
            causes[unit] = reason
        losses.append({"unit": unit, "ue": first.ue, "release": first.release,
                       "deadline": first.deadline, "reason": causes[unit],
                       "missed_packets": len(missed)})
    return losses


def score(episode, result):
    nues = len(episode.trace[0])
    air, served, padding, granted = ([0] * nues for _ in range(4))
    occupied, available = 0, 0
    for t, prbs, caps, used, received in result.grants:
        if episode.scenario.score_start <= t < episode.scenario.score_end:
            occupied += sum(prbs)
            if episode.scenario.radio.symbols(t):
                available += episode.scenario.radio.prbs
            for u, (cap, payload, delivered) in enumerate(zip(caps, used, received, strict=True)):
                air[u] += payload
                served[u] += delivered
                padding[u] += cap - payload
                granted[u] += cap
    by_class = counts(episode, result)
    met, offered = by_class["protected"]
    scores = dict(compliant=bool(offered) and 20 * (offered - met) <= offered,
                  padding=sum(padding), used_competitor=sum(air[1:]),
                  granted_competitor=sum(granted[1:]),
                  dropped=len(result.dropped),
                  dropped_scored=sum(p.id in result.dropped and p.logical in episode.score_ids
                                     for p in episode.packets),
                  jain=share(sum(served) ** 2, nues * sum(x * x for x in served)),
                  first_lend=result.loans[0][0] if result.loans else None,
                  first_enabled=result.loan_enabled[0] if result.loan_enabled else None,
                  loan_groups=sum(n for _, n in result.loans), expiry=result.expiry, ack=result.ack,
                  capacity_checks=result.capacity_checks, mpc_modes=result.plan_modes,
                  prb_used=occupied, prb_available=available, dl_prb_utilization=share(occupied, available))
    for key, (success, total) in by_class.items():
        scores[key + "_met"] = success
        scores[key + "_offered"] = total
    if episode.scenario.traffic.mode == "xr":
        for key, (success, total) in counts(episode, result, packets=True).items():
            scores[key + "_packets_met"] = success
            scores[key + "_packets_offered"] = total
    return scores


def bootstrap(pairs):
    arr = np.asarray(pairs, dtype=float)
    totals = arr.sum(axis=0)
    if not totals[1]:
        return [None, None, None]
    rng = np.random.default_rng(BOOTSTRAP_SEED)
    indices = rng.integers(len(arr), size=(BOOTSTRAP_DRAWS, len(arr)))
    replicas = arr[indices].sum(axis=1)
    valid = replicas[:, 1] > 0
    q = np.quantile(replicas[valid, 0] / replicas[valid, 1], (0.025, 0.975))
    return [float(totals[0] / totals[1]), *map(float, q)]


def aggregate(rows, factors):
    index = defaultdict(list)
    for row in rows:
        index[tuple(row[key] for key in factors)].append(row)
    out = []
    for group, members in index.items():
        data = dict(zip(factors, group, strict=True), n=len(members))
        for k in (*CLASSES, "oracle"):
            pairs = [(r[k + "_met"], r["cell_offered" if k == "oracle" else k + "_offered"])
                     for r in members]
            data[k + "_met"] = sum(pair[0] for pair in pairs)
            data[k + "_offered"] = sum(pair[1] for pair in pairs)
            data[k + "_ci"] = bootstrap(pairs)
        data["milp"] = sum(row["oracle_mode"] == "MILP" for row in members)
        data["compliant"] = sum(r["compliant"] for r in members)
        for key in ("padding", "dropped", "dropped_scored", "loan_groups", "capacity_checks"):
            data[key] = sum(r[key] for r in members)
        jain = [r["jain"] for r in members if r["jain"] is not None]
        data["jain"] = share(sum(jain), len(jain))
        out.append(data)
    return out
