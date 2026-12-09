"""Scoring and paired-seed bootstrap."""

from collections import defaultdict

import numpy as np

from .config import BOOTSTRAP_DRAWS, BOOTSTRAP_SEED

CLASSES = ("inherited", "new", "protected", "competitor", "cell")


def on_time(p, completions):
    return p.deadline is not None and completions.get(p.id, float("inf")) <= p.deadline


def share(n, d):
    return n / d if d else None


def counts(episode, result, *, legacy=False):
    """A duplicate is a second physical load, but shares one logical outcome."""
    offered = {}
    met = set()
    for p in episode.packets:
        if not legacy:
            eligible = p.logical in episode.score_ids
        elif p.kind == "competitor":
            eligible = 321 <= p.release < 389
        else:
            eligible = p.kind in ("inherited", "new") and 321 <= p.release < 369
        if eligible:
            offered[p.logical] = p.kind
            if on_time(p, result.completed):
                met.add(p.logical)
    by_class = {key: [0, 0] for key in CLASSES}
    for logical, kind in offered.items():
        groups = (kind, "protected", "cell") if kind in ("inherited", "new") else (kind, "cell")
        for group in groups:
            by_class[group][0] += logical in met
            by_class[group][1] += 1
    return by_class


def score(episode, result):
    nues = len(episode.trace[0])
    air, served, padding, granted = ([0] * nues for _ in range(4))
    for t, _, caps, used, received in result.grants:
        if episode.scenario.score_start <= t < episode.scenario.score_end:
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
                  capacity_checks=result.capacity_checks, mpc_modes=result.plan_modes)
    for key, (success, total) in by_class.items():
        scores[key + "_met"] = success
        scores[key + "_offered"] = total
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
