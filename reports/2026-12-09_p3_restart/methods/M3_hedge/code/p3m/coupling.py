"""Baseline timing, premise oracle and paired M10 evaluation."""

from collections import defaultdict
from dataclasses import dataclass, replace
from random import Random
from functools import cached_property
from itertools import product

import numpy as np

from p3m.migration import slots
from p3m.mobility import COHORT_W, SLOT_MS, EpisodeInputs
from p3m.policies import Policy, Spec
from p3m.sim import Episode, FIFO
from p3m.traffic import cbr, index_arrivals, pending_packet, xr_frame_batches

B0_GRID = tuple((offset, ttt, residual) for (offset, ttt), residual in product(
    ((3, 0), (3, 40), (4, 40), (5, 64)), (.5, 2, 5)))
BASELINES = {
    "B0": B0_GRID,
    "B1": B0_GRID,
    "B2": tuple((offset, ttt, residual) for (offset, ttt), residual in product(
        ((3, 80), (3, 160), (3, 256), (5, 80)), (.5, 2, 5))),
    "B3": tuple((offset, 0, residual) for offset, residual in product((3, 4, 6, 8), (.5, 2, 5))),
}
WEIGHTS = (.5, 1, 2, 4, 8)
B2_TIMER_GRID = tuple((3, wait, residual) for wait, residual in product((40, 80, 160, 320), (.5, 2, 5)))


def ready_commit(ep, start, earliest, threshold_ms):
    copy, _ = ep.copy(start)
    residual_limit = threshold_ms * ep.model.mb_ms
    return next((start+i for i in range(earliest-start, len(copy.residual))
                 if copy.completed[i] and (copy.completed[i] >= 3 or copy.residual[i] <= residual_limit)),
                ep.maximum_commit)


def static_radio(ep, offset, ttt):
    trigger = ep.a3(offset, ttt)
    requested = ep.limit if trigger is None else trigger
    ho = ep.radio_interval(requested)[0]
    reason = "rf_recovery" if ho < requested else "cap_fallback" if trigger is None else "radio_event"
    return requested, ho, reason


def baseline(ep, arm, knobs, prep=None, fixed_wait=False):
    offset, ttt, threshold_ms = knobs
    if fixed_wait:
        requested = ep.anchor + slots(ttt, SLOT_MS)
        ho = ep.radio_interval(requested)[0]
        reason = "rf_recovery" if ho < requested else "static_wait"
    else:
        requested, ho, reason = static_radio(ep, offset, ttt)
    use_hint = arm != "B0" and ep.hint <= ho
    if prep is None:
        start = ep.hint if use_hint and ep.hint_correct else ho
        wasted_until = ho if use_hint and not ep.hint_correct else None
    else:
        start, wasted_until = prep
    commit = ready_commit(ep, start, max(ho, start), threshold_ms)
    return ep.plan(requested, start, commit, reason, wasted_until)


@dataclass(frozen=True)
class Outcome:
    met: int
    offered: int
    rival_met: int
    rival_offered: int
    be_bytes: int
    be_offered: int


def interval_bytes(prefix, start, end):
    return prefix[np.maximum(start, end)] - prefix[start]


class Evaluation:
    def __init__(self, cell, seed, engine, weight=1, link_mode=None, measure_link=False, legacy_link_route=False):
        self.ep = EpisodeInputs(cell, seed)
        self.engine = engine
        self.link_mode = link_mode or getattr(cell, "link_mode", "legacy")
        self.measure_link = measure_link
        self.legacy_link_route = legacy_link_route
        self.set_weight(weight)
        capacities = self.ep.capacity[:, :self.ep.stop]
        self.prefix = np.pad(np.cumsum(capacities, axis=1), ((0, 0), (1, 0)))
        self.eval_count = 0

    def set_weight(self, weight):
        self.spec = Spec("EDF-drop-530", "EDF-drop", drop_margin=530, weight=weight)
        self.memo = {}
        self.forwarded_fifo = {}
        self.link_stats = {}
        self.payload_bytes = {}
        self.all_fifo_bytes = {}

    @property
    def deadline_end(self):
        """Exclusive prefix boundary for completions on or before the deadline."""
        return np.minimum(self.ep.deadlines + 1, self.ep.stop)

    def solo_met(self, plan):
        ep = self.ep
        arrival = np.minimum(self.optimistic_ingress(plan), ep.stop)
        s, d = arrival, self.deadline_end
        if plan.ho == ep.stop:
            rate = self.prefix[0]
            air = interval_bytes(rate, s, np.minimum(d, plan.target_out))
            air += interval_bytes(rate, np.maximum(s, plan.target_back), d)
        else:
            air = interval_bytes(self.prefix[0], s, np.minimum(d, plan.ho))
            start_b = np.maximum(s, plan.resume)
            air += interval_bytes(self.prefix[1], start_b, np.minimum(d, plan.target_out))
            air += interval_bytes(self.prefix[1], np.maximum(start_b, plan.target_back), d)
        return air >= ep.sizes

    @cached_property
    def rival_solo(self):
        from p3m.mobility import downlink_capacity

        ep = self.ep
        all_metrics = np.zeros((len(COHORT_W), 4), dtype=np.int64)
        t = ep.traffic
        source = replace(t, frame_mean=t.rival_frame_mean, frame_sd=t.rival_frame_sd)
        for site, seed in enumerate((ep.seed, ep.seed+83911)):
            for ue in range(1, ep.cell.rivals + 1):
                mcs = ep.rival_mcs[site][:ep.stop, ue-1]
                prefix = np.r_[0, np.cumsum(downlink_capacity(ep.scenario.radio, mcs))]
                rng = Random(seed + 5303*ue)
                frames = tuple((release, sum(sizes)) for release, sizes in
                               xr_frame_batches(source, t.competitor_stop, SLOT_MS, rng))
                if t.extra_competitor_packets_per_slot:
                    be = tuple(cbr(t.first, t.competitor_stop, t.bytes,
                                   t.extra_competitor_packets_per_slot, rng.random()))
                else:
                    be = ()
                for i, end in enumerate(ep.ends):
                    for release, size in frames:
                        if ep.start <= release < end:
                            all_metrics[i, 0] += prefix[min(ep.stop, release+t.rival_deadline+1)] - prefix[release+t.competitor_path] >= size
                            all_metrics[i, 1] += 1
                    offered = sum(size for release, size in be if ep.start <= release < end)
                    all_metrics[i, 2:] += offered
        return all_metrics

    @cached_property
    def slot_layout(self):
        ep = self.ep
        first, second = ep.packets()
        rival_a = tuple(p for p in first if p.ue)
        p = tuple(p for p in first if not p.ue)
        layouts = []
        for site, rivals in enumerate((rival_a, second)):
            arrivals = index_arrivals(rivals)
            traces = np.column_stack((ep.mcs[site, :ep.stop], ep.rival_mcs[site][:ep.stop]))
            trace = tuple(map(tuple, traces.tolist()))
            layouts.append((rivals, arrivals, trace))
        return p, tuple(layouts)

    def slot_met(self, plan):
        """Run two unmodified M10 policy instances and transfer source RLC FIFO at HO."""
        ep = self.ep
        p, layout = self.slot_layout
        shared = self.link_mode != "legacy"
        if shared:
            from p3m.ladder_link import arrivals as link_arrivals

            arrivals, _, _ = link_arrivals(ep, plan, share_state=self.link_mode == "shared",
                                           legacy_route=self.legacy_link_route)
        else:
            arrivals = ep.ingress(plan)
        incoming = (defaultdict(list), defaultdict(list))
        for packet in p:
            t = int(arrivals[packet.frame])
            if t <= packet.deadline:
                incoming[int(t >= plan.ho)][t].append(replace(packet, arrival=t))
        episodes, states, policies = [], [], []
        for site, (rivals, rival_arrivals, trace) in enumerate(layout):
            if site == 1:
                gaps = ((plan.ho, plan.resume), (plan.target_out, plan.target_back))
            elif plan.ho == ep.stop:
                gaps = ((plan.target_out, plan.target_back),)
            else:
                gaps = ()
            if any(a < b for a, b in gaps):
                trace = list(trace)
                for a, b in gaps:
                    trace[a:b] = [(-1, *row[1:]) for row in trace[a:b]]
            merged = dict(rival_arrivals)
            for t, packets in incoming[site].items():
                merged[t] = (*merged.get(t, ()), *packets)
            episode = Episode(ep.scenario, ep.seed, rivals, frozenset(), trace, merged,
                              frozenset(), (), {})
            episodes.append(episode)
            states.append(episode.initialize())
            policies.append(Policy(self.spec, ep.scenario))
        a, b = episodes
        sa, sb = states
        a.advance(sa, policies[0], 0, plan.ho)
        b.advance(sb, policies[1], 0, plan.ho)
        carried = (0,) * len(COHORT_W)
        self.all_fifo_bytes[self.score_key(plan)] = sa.queues[0].bytes if plan.ho < ep.stop else 0
        if plan.ho < ep.stop:
            carried = tuple(sum(left for packet, left in sa.queues[0].entries
                                if ep.start <= packet.release < end)
                            for end in ep.ends)
            if shared:
                after, fifo_ready, stats, hops = link_arrivals(
                    ep, plan, sa.queues[0].bytes, self.link_mode == "shared", self.measure_link,
                    self.legacy_link_route, details=True)
                self.payload_bytes[self.score_key(plan)] = tuple(
                    int(np.dot(ep.sizes[window], hops[window])) for window in ep.windows)
                if stats is not None:
                    self.link_stats[self.score_key(plan)] = stats
                for (rivals, rival_arrivals, _), episode in zip(layout, episodes, strict=True):
                    for t in tuple(episode.arrivals):
                        if t >= plan.ho:
                            episode.arrivals[t] = rival_arrivals.get(t, ())
                for packet in p:
                    t = int(after[packet.frame])
                    if plan.ho <= t <= packet.deadline:
                        b.arrivals[t] = (*b.arrivals.get(t, ()), replace(packet, arrival=t))
                if fifo_ready < ep.stop:
                    carried_packets = tuple(pending_packet(packet, left, fifo_ready)
                                            for packet, left in sa.queues[0].entries)
                    b.arrivals[fifo_ready] = (*carried_packets, *b.arrivals.get(fifo_ready, ()))
            else:
                sb.queues = (sa.queues[0], *sb.queues[1:])
            sa.queues = (FIFO(), *sa.queues[1:])
            sb.discarded_frames.update(k for k in sa.discarded_frames if k[0] == 0)
            a.advance(sa, policies[0], plan.ho, ep.stop)
            b.advance(sb, policies[1], plan.ho, ep.stop)
        completed = sa.result.completed | sb.result.completed
        protected = np.ones(len(ep.releases), dtype=bool)
        for packet in p:
            protected[packet.frame] &= packet.id in completed and completed[packet.id] <= packet.deadline
        rival_numbers = np.zeros((len(COHORT_W), 4), dtype=np.int64)
        for rivals, _, _ in layout:
            grouped = defaultdict(list)
            for packet in rivals:
                if packet.release < ep.start or packet.release >= ep.ends[-1]:
                    continue
                if packet.frame is not None:
                    grouped[packet.ue, packet.frame].append(packet)
                else:
                    for i, end in enumerate(ep.ends):
                        if packet.release < end:
                            rival_numbers[i, 2] += packet.size * (completed.get(packet.id, ep.stop) < end)
                            rival_numbers[i, 3] += packet.size
            for packets in grouped.values():
                on_time = all(p.id in completed and completed[p.id] <= p.deadline for p in packets)
                for i, end in enumerate(ep.ends):
                    if packets[0].release < end:
                        rival_numbers[i, 0] += on_time
                        rival_numbers[i, 1] += 1
        self.forwarded_fifo[self.score_key(plan)] = carried
        if shared and plan.ho == ep.stop:
            self.payload_bytes[self.score_key(plan)] = (0,) * len(COHORT_W)
        return protected, rival_numbers

    def optimistic_ingress(self, plan):
        ep = self.ep
        if self.link_mode == "legacy" or self.legacy_link_route:
            return ep.ingress(plan)
        from p3m.ladder_link import optimistic_arrivals, path_inputs

        departures, base, remote = path_inputs(ep, plan)
        return optimistic_arrivals(departures, base, remote, plan.ho, slots(ep.cell.cross, SLOT_MS))

    def score_key(self, plan):
        # An arrival on the deadline and a discarded late arrival are distinct.
        arrivals = np.minimum(self.optimistic_ingress(plan), self.ep.deadlines + 1)
        key = plan.ho, plan.resume, arrivals.tobytes(), plan.target_out, plan.target_back
        if self.link_mode != "legacy":
            # Identical optimistic ingress can hide different state reservations
            # or remote traffic before the FIFO batch joins at HO.
            key += (plan.commit, plan.end_break, plan.state_transfers if self.link_mode == "shared" else ())
        if plan.early_freeze is not None or plan.input_transfers:
            key += (plan.early_freeze, plan.input_transfers)
        return key

    def score(self, plan):
        # Two plans with identical ingress/gaps deliver identical frames.
        key = self.score_key(plan)
        if key not in self.memo:
            self.eval_count += 1
            if self.engine == "slot":
                met, rival = self.slot_met(plan)
                if np.any(met & ~self.solo_met(plan)):
                    raise AssertionError("M10 service exceeds solo scheduling envelope")
            else:
                met, rival = self.solo_met(plan), self.rival_solo
            self.memo[key] = tuple(Outcome(int(np.count_nonzero(met & w)), int(np.count_nonzero(w)),
                                           *(int(v) for v in rv))
                                  for w, rv in zip(self.ep.windows, rival, strict=True))
        return self.memo[key]

    def latest_ingress(self, hos, resumes):
        """Invert optimistic per-frame solo capacity for all zero-RLF oracle HOs."""
        ep = self.ep
        a, b = self.prefix
        ends = self.deadline_end[None, :]
        h = np.minimum(ends, hos[:, None])
        starts = resumes[:, None]
        b_available = interval_bytes(b, starts, ends)
        need_a = ep.sizes - b_available
        pre = np.searchsorted(a, a[h] - need_a, side="right") - 1
        post = np.searchsorted(b, b[ends] - ep.sizes, side="right") - 1
        return np.where(need_a > 0, pre, post)

    def oracle(self, arms, step_ms, max_extra=0):
        """Two-dimensional grid of feasible handovers and commits, pruned by solo capacity."""
        ep = self.ep
        step = slots(step_ms, SLOT_MS)
        assert step > 0
        choices = list(dict.fromkeys(arms))
        valid = [p for p in choices if p.rlf == 0]
        positions = range(ep.anchor, ep.limit + 1, step)
        hos = sorted(set(positions) | {ep.limit} | {p.ho for p in valid})
        radios = [ep.radio_interval(h) for h in hos]
        keep = [(h, r[1]) for h, r in zip(hos, radios, strict=True) if r[2] == 0]
        self.oracle_bounds = ((None, False), (None, False))
        if not keep:
            return (None, None)
        hos, resumes = np.array(keep).T
        latest = self.latest_ingress(hos, resumes)
        start = min(ep.anchor, ep.hint) if ep.hint_correct else ep.anchor
        commits = np.array(sorted(set(range(ep.anchor, ep.maximum_commit+1, step))
                                  | set(hos) | {p.commit for p in valid} | {ep.maximum_commit}))
        trace, _ = ep.copy(start)
        breaks = np.array([c + slots(ep.model.blocking_ms(trace.residual[c-start]), SLOT_MS) for c in commits])
        departures = np.asarray([ep.edge_departures(c, d) for c, d in zip(commits, breaks, strict=True)])
        targets = ep.releases[None, :] >= commits[:, None]
        delay = np.where(targets, ep.traffic.path_b, ep.traffic.path_a)
        counts = []
        # Batch rows to avoid constructing the full HO x commit x frame tensor.
        for batch in range(0, len(hos), 24):
            h = hos[batch:batch+24, None, None]
            ingress = departures + delay + ((departures >= h) != targets) * slots(ep.cell.cross, SLOT_MS)
            met = ingress <= latest[batch:batch+24, None, :]
            counts.append(np.stack([np.count_nonzero(met[:, :, w], axis=2) for w in ep.windows], axis=2))
        upper = np.concatenate(counts)
        raw = [self.score(p) for p in valid]
        winners, bounds = [], []
        for w in range(len(COHORT_W)):
            best = max(((row[w].met, p) for p, row in zip(valid, raw, strict=True)), key=lambda x: x[0],
                       default=(-1, None))
            flat = upper[:, :, w].ravel()
            order = np.argsort(-flat, stable=True) if self.engine == "slot" else (int(np.argmax(flat)),)
            exact = True
            scored_before = self.eval_count
            for i in order:
                if flat[i] <= best[0]:
                    break
                if max_extra and self.eval_count - scored_before >= max_extra:
                    exact = False
                    break
                h, c = divmod(int(i), len(commits))
                plan = ep.plan(int(hos[h]), start, int(commits[c]), "hindsight")
                actual = self.score(plan)[w].met
                if actual > flat[i]:
                    raise AssertionError(("oracle capacity mismatch", plan, actual, flat[i]))
                if actual > best[0]:
                    best = actual, plan
            winners.append(best[1])
            bounds.append((best[0] if exact else max(best[0], int(flat.max())), exact))
        self.oracle_bounds = tuple(bounds)
        return tuple(winners)
