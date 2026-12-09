"""Training utilities shared across the arrival and release deadline policies."""

from collections import defaultdict
from csv import DictReader
from dataclasses import replace
from itertools import product

from bridge_audit import metrics_by_slot, verify_inputs
from bridge_experiment import paired_rows, frame_outcomes, slots
from screen import WEIGHTS

from p3m.config import pf_defaults
from p3m.policies import Spec
from p3m.sim import Episode


def scheduler_grid(base, *, reform=False):
    """The production I1 grid, with symmetric EDF and SMEC for the reform."""
    alpha, pf_ms, _ = pf_defaults(base.radio.slot_ms)
    policies = (Spec("EDF", "EDF"), Spec("SMEC", "SMEC", pf_alpha=alpha, pf_ms=pf_ms)) if reform else (
        Spec("EDF-drop", "EDF-drop", drop_margin=530),
        Spec("shed", "shed", drop_margin=base.radio.rbg_size))
    return {f"{spec.name}@{weight:g}": replace(spec, name=f"{spec.name}@{weight:g}", weight=weight)
            for spec, weight in product(policies, WEIGHTS)}


def compact_pair(outputs):
    return tuple((None, None, frames) for _, _, frames in outputs)


class PairedRuns:
    """Reuse identical packet branches and warm state across scheduler knobs."""

    def __init__(self, base, trace, seed, *, diagnostics=False):
        self.base, self.trace, self.seed = base, trace, seed
        self.diagnostics = diagnostics
        self.episodes = {}
        self.results = {}
        self.verified = set()
        self.episode_fingerprints = {}

    def branch(self, scenario):
        try:
            return self.episodes[scenario]
        except KeyError:
            pass
        ep = Episode.build(scenario, self.seed, trace=self.trace)
        # Distinct clocks or edge thresholds that produce the same packets
        # are observationally equivalent within this trace.
        key = (ep.packets, ep.omitted, scenario.traffic.generator,
               scenario.bridge.discard_at_gnb, scenario.bridge.ingress_budget)
        shared = self.episode_fingerprints.get(key)
        if shared is None:
            shared = ep, ep.warmup(log=self.diagnostics)
            self.episode_fingerprints[key] = shared
        self.episodes[scenario] = shared
        return shared

    def pair(self, bridge, spec, stale=False):
        if bridge.tag and bridge.tag_rivals:
            bridge = replace(bridge, cn=0, rival_cn=None, window=0, extra_offset=0)
        if bridge.extra_offset == 0:
            bridge = replace(bridge, window=0)
        altered = replace(self.base, bridge=bridge, traffic=replace(self.base.traffic, stale_edge=stale))
        ctl = replace(altered, bridge=replace(bridge, extra_offset=0, window=0, hold_budget=None),
                      traffic=replace(altered.traffic, generator="none"))
        control, control_warm = self.branch(ctl)
        cutover, cutover_warm = self.branch(altered)
        key = id(control), id(cutover)
        if key not in self.verified:
            verify_inputs(control, cutover)
            self.verified.add(key)
        outcomes = []
        for ep, warm in ((control, control_warm), (cutover, cutover_warm)):
            key = id(ep), spec
            if key not in self.results:
                run = ep.run(spec, warm=warm)
                frames = frame_outcomes(ep, run)
                self.results[key] = (ep, run if self.diagnostics else None, frames)
            outcomes.append(self.results[key])
        return outcomes


def training_tables(source):
    buckets = defaultdict(lambda: defaultdict(lambda: [0] * 5))
    ids = defaultdict(set)
    with open(source, newline="") as f:
        for row in DictReader(f):
            key = row["generator"], int(row["offset_ms"]), int(row["window_ms"])
            name = row["arm"], row["spec"], row["knobs"]
            ids[key, name].add((row["cell"], row["seed"]))
            acc = buckets[key][name]
            for i, field in enumerate(("cutover_p_met", "control_p_met", "cutover_c_met",
                                       "control_c_met", "cutover_c_offered")):
                acc[i] += int(row[field])
    for key, candidates in buckets.items():
        n = len(set.intersection(*(ids[key, name] for name in candidates)))
        assert n and all(len(ids[key, name]) == n for name in candidates), (key, n)
        assert len({acc[-1] for acc in candidates.values()}) == 1
    return buckets


def training_order(candidate, scores, floor, criterion="protected"):
    p, p0, c, c0, _ = scores
    deficit = max(0, floor - min(c, c0))
    if criterion == "rivals":
        return -deficit, c, p, p0, candidate
    if criterion == "loss":
        return -deficit, p - p0, p, c, candidate
    return -deficit, p, c, p0, candidate


def group_training(jobs, seeds, *, pilot=False):
    """Ten fresh train seeds per generator balanced over two M10 anchors."""
    subset = []
    for generator in sorted({j["generator"] for j in jobs}):
        pool = [j for j in jobs if j["generator"] == generator]
        a = max(pool, key=lambda j: (j["regime"] == "urban_micro_cg_g1", j["load"],
                                     j["competitors"], j["variant"] == "long-hold",
                                     j["variant"] in ("nominal", "g3_break_ms=7", "g6_hold_ms=5")))
        b = max(pool, key=lambda j: (j["regime"] == "urban_macro_vr_g3", j["load"] == .9,
                                     j["competitors"] == 1, j["variant"] != a["variant"]))
        for index, seed in enumerate(seeds):
            subset.append((a if pilot or index % 2 == 0 else b, seed))
    return subset
