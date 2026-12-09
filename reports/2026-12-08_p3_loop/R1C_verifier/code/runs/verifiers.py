"""R1C decision policies. Forecasts consume a pre-decision snapshot only."""

from __future__ import annotations

from copy import deepcopy
from dataclasses import dataclass, replace
from math import ceil, inf
from random import Random

import numpy as np

from p3m.policies import Policy
from p3m.sim import Episode
from p3m.traffic import generate
from runs.verifier_premise import edf, frame_scores, counts
from runs.verifier_summary import action_order

HISTORY_MS = 40
V0_GRID = (0.7, 0.9, 1.1, 1.3)
V1_GRID = (0, 2, 5, 10)
V2_GRID = ((2, 50), (2, 200), (4, 50), (4, 200))
V3_GRID = (0.8, 0.9, 0.95)
V4_GRID = ((8, 0.1), (8, 0.3), (24, 0.1), (24, 0.3))


@dataclass(frozen=True)
class Observation:
    slot: int
    scenario: object
    state: object
    scheduler: Policy
    channel: tuple
    released: tuple
    omitted: frozenset
    no_change: Observation | None = None


def observe(episode, slot, weight):
    """Stop before ingress/service at slot. Keep source telemetry for packets already released."""
    scene = episode.scenario
    if not (scene.t0 <= slot < scene.stop) or scene.harq or scene.deadline_clock != 'release':
        raise ValueError('Expected a post-warmup, release-clock observation with HARQ off')
    state, rr = episode.warmup()
    spec = edf(weight)
    scheduler = Policy(spec, scene, throughput=rr.historical_throughput(spec.pf_ms, state.result.grants),
                       cursor=rr.cursor, rates=rr.rates.copy())
    episode.advance(state, scheduler, scene.t0, slot)
    released = tuple(packet for packet in episode.packets if packet.release < slot)
    visible = {packet.id for packet in released}
    state.result.offered = released
    state.result.dropped = {pid: entry for pid, entry in state.result.dropped.items() if pid in visible}
    return Observation(slot, replace(scene, channel=None), state, replace(scheduler, scenario=None),
                       episode.trace[:slot], released, episode.omitted & visible)


def recent(obs, history_ms=HISTORY_MS):
    t = obs.scenario.traffic
    size = round(history_ms / obs.scenario.radio.slot_ms)
    floor = max(0, obs.slot - size)
    packets = [p for p in obs.released if p.release >= floor and p.id not in obs.omitted]
    history = obs.state.result.grants[floor:obs.slot]
    service = sum(row[4][0] for row in history) / max(len(history), 1)
    offered = sum(p.size for p in packets) / max(len(history), 1)
    radio = obs.scenario.radio
    capacity = sum(radio.capacities(row[0], radio.symbols(slot))[-1]
                   for slot, row in enumerate(obs.channel[floor:], floor)) / max(len(history), 1)
    frames = {p.frame: p.release for p in packets if p.ue == 0}
    phase = max(frames.values(), default=obs.slot - 1)
    period = 1000 / (t.fps * radio.slot_ms)
    return service, offered / max(capacity, 1), phase, period


def release_forecast(obs, traffic, window_ms, stats):
    _, _, phase, period = stats
    radio = obs.scenario.radio
    cut = traffic.cutover
    start = obs.slot
    end = cut + round(window_ms / radio.slot_ms)
    step = max(1, ceil((start - phase) / period))
    return [round(phase + i * period) for i in range(step, ceil((end + 1 - phase) / period))]


def delays(obs, traffic, releases):
    cut = traffic.cutover
    # Only already released old packets can contribute a known in-flight tail.
    old_drained = max((p.arrival + 1 for p in obs.released
                       if p.ue == 0 and p.id not in obs.omitted), default=cut)
    new = [r for r in releases if r >= cut]
    flush = max(old_drained, new[0] + traffic.path_b + traffic.hold_flush) if new else cut
    for release in releases:
        if release < cut:
            wait = traffic.forwarding_start is not None and release >= traffic.forwarding_start
            hold = (cut - release if traffic.generator == 'G4'
                    and release >= cut - traffic.hold_slots else 0)
            yield release, traffic.path_a + (traffic.forwarding_slots if wait else 0) + hold, bool(wait or hold)
            continue
        blocked = 0
        path = traffic.path_b
        match traffic.generator:
            case 'G2' if release < cut + traffic.overlap and traffic.suppress_duplicates:
                path = min(traffic.path_a, path)
            case 'G3':
                blocked = max(0, cut + traffic.downtime - release)
            case 'G6':
                blocked = max(0, flush - release - path)
        yield release, path + blocked, blocked > 0


def predict_rule(obs, options, window, method, knob, *, history_ms=HISTORY_MS):
    stats = recent(obs, history_ms)
    rate, load, _, _ = stats
    radio = obs.scenario.radio
    backlog = obs.state.queues[0].bytes
    reference = obs.scenario.traffic.path_a
    answers = {}
    for action, traffic in options.items():
        forecast = release_forecast(obs, traffic, window, stats)
        paths = list(delays(obs, traffic, forecast))
        if method == 'V0':
            answer = sum(blocked for _, _, blocked in paths)
            # Over threshold, prefer to give the current busy RAN state time to change.
            answer += int(load > knob and traffic.cutover == obs.slot)
        elif method == 'V1':
            answer = 0
            for release, path, _ in paths:
                def misses(delay):
                    work = max(0, backlog - rate * (release - obs.slot + delay)) + traffic.frame_mean
                    slots = work / rate if rate > 0 else inf
                    return delay + slots + knob / radio.slot_ms > traffic.deadline
                answer += int(misses(path)) - int(misses(reference))
        else:
            raise ValueError(method)
        answers[action] = float(answer)
    return answers


def future_channel(obs, stop, rng, *, block=8, history_ms=HISTORY_MS):
    """Sample contiguous recent multivariate MCS blocks conditioned on the last state."""
    history = obs.channel[-round(history_ms / obs.scenario.radio.slot_ms):]
    output = list(obs.channel)
    starts = range(max(1, len(history) - block))
    for _ in range(obs.slot, stop, block):
        last = output[-1]
        dist = [sum(abs(a - b) for a, b in zip(last, history[i], strict=True)) for i in starts]
        threshold = sorted(dist)[min(3, len(dist) - 1)]
        start = rng.choice([i for i, d in zip(starts, dist, strict=True) if d <= threshold])
        output.extend(history[start + 1:start + 1 + block] or [last])
    if len(output) < stop:
        output.extend([output[-1]] * (stop - len(output)))
    return tuple(output[:stop])


def forecast_episode(obs, traffic, trace, seed, source_end, *, history_ms=HISTORY_MS):
    """Sample new releases and leave previously scheduled ingress and the RLC prefix intact."""
    scene = replace(obs.scenario, traffic=traffic, stop=len(trace), score_end=source_end)
    level, _, offset, _, _ = traffic.competitor_burst
    end = min(obs.slot, traffic.offered_start + offset) if traffic.competitor_profile == 'burst' else obs.slot
    start = max(traffic.first, end - round(history_ms / scene.radio.slot_ms))
    samples = sum(p.ue > 0 and p.frame is None and start <= p.release < end for p in obs.released)
    rate = samples / max(1, end - start) / traffic.competitors
    sample = replace(traffic, first=obs.slot, offered_stop=source_end, competitor_stop=source_end,
                     competitor_rate=rate, burst_scale=rate / level,
                     extra_competitor_packets_per_slot=rate)
    generated, skipped = generate(replace(scene, traffic=sample), seed)
    id_offset = 1 + max((p.id for p in obs.released), default=-1)
    logical_offset = 1 + max((p.logical for p in obs.released), default=-1)
    frame_offsets = dict.fromkeys(range(traffic.competitors + 1), 0)
    for p in obs.released:
        if p.frame is not None:
            frame_offsets[p.ue] = max(frame_offsets[p.ue], p.frame + 1)
    old_drained = max((p.arrival + 1 for p in obs.released if p.ue == 0 and p.id not in obs.omitted), default=0)
    future = []
    for p in generated:
        if p.release < obs.slot:
            # A sampled burst may have started before the current observation.
            continue
        arrival = p.arrival
        if traffic.generator == 'G6' and p.ue == 0 and p.release >= traffic.cutover:
            arrival = max(arrival, old_drained)
        future.append(replace(p, id=p.id + id_offset, logical=p.logical + logical_offset, arrival=arrival,
                              frame=None if p.frame is None else p.frame + frame_offsets[p.ue]))
    omitted = obs.omitted | frozenset(p.id for p in future if p.id - id_offset in skipped)
    return Episode.build(scene, seed, packets=(*obs.released, *future), omitted=omitted, trace=trace)


def replay_from_observation(obs, episode):
    state = deepcopy(obs.state)
    policy = deepcopy(obs.scheduler)
    policy.scenario = episode.scenario
    episode.advance(state, policy, obs.slot, episode.scenario.stop)
    return frame_scores(episode, state.result)


def predict_replay(obs, options, window, knob, *, rng_seed=27183, reorder=False, history_ms=HISTORY_MS):
    samples, horizon = knob
    slot_ms = obs.scenario.radio.slot_ms
    span = round(min(horizon, window) / slot_ms)
    focus = obs.scenario.traffic
    source_end = max(t.cutover for t in options.values()) + span + focus.frame_jitter + 1
    stop = source_end + max(focus.path_a, focus.path_b, focus.competitor_path or 0) + max(
        focus.deadline, focus.rival_deadline or 0) + focus.frame_jitter + 1
    rng = Random(rng_seed)
    answers = dict.fromkeys(options, 0.0)
    clean_obs = obs.no_change or obs
    clean = replace(clean_obs.scenario.traffic, generator='none', forwarding_start=None, forwarding_slots=0)
    for _ in range(samples):
        trace = future_channel(obs, stop, rng, history_ms=history_ms)
        seed = rng.randrange(2**32)
        control = replay_from_observation(clean_obs, forecast_episode(clean_obs, clean, trace, seed,
                                                                      source_end, history_ms=history_ms))
        for action, traffic in options.items():
            scored = replay_from_observation(obs, forecast_episode(obs, traffic, trace, seed, source_end,
                                                                    history_ms=history_ms))
            cut = traffic.cutover
            def met(out, lower, upper):
                return counts(out, lower, upper, reorder=reorder)['protected_met']
            loss = met(control, cut, cut + span) - met(scored, cut, cut + span)
            if obs.no_change is not None:
                trigger = clean.cutover
                loss += met(control, trigger, cut - 1) - met(scored, trigger, cut - 1)
            answers[action] += loss / samples
    return answers


def conformal_radius(episodes, coverage):
    """Use one maximum error per seed, including every possible recheck and action."""
    errors = sorted(max(episode) for episode in episodes)
    rank = ceil((len(errors) + 1) * coverage)
    return max(0.0, errors[rank - 1]) if rank <= len(errors) else inf


def choose(predictions, fixed, *, radius=0.0, epsilon=1, abstain=False):
    best = min(predictions, key=lambda action: (predictions[action], action != fixed, action_order(action)))
    if abstain:
        if best != fixed and predictions[best] + 2 * radius >= predictions[fixed]:
            best = fixed
        if predictions[best] + radius > epsilon:
            return fixed, False
    return best, True


def features(obs, traffic, window, *, history_ms=HISTORY_MS):
    rate, load, _, _ = recent(obs, history_ms)
    queues = obs.state.queues
    return (queues[0].bytes, sum(q.bytes for q in queues[1:]), rate, load, obs.channel[-1][0],
            float(np.std([row[0] for row in obs.channel[-16:]])),
            traffic.cutover - obs.slot, traffic.path_a, traffic.path_b, traffic.forwarding_slots,
            traffic.deadline, traffic.downtime, traffic.hold_slots, traffic.hold_flush, window,
            *(int(traffic.generator == g) for g in ('G1', 'G2', 'G3', 'G4', 'G5', 'G6')))


@dataclass(frozen=True)
class BoostedStumps:
    intercept: float
    stumps: tuple

    def predict(self, features):
        return self.intercept + sum(left if features[col] <= limit else right
                                    for col, limit, left, right in self.stumps)

    @classmethod
    def fit(cls, features, targets, knob):
        rounds, rate = knob
        x = np.asarray(features, dtype=float)
        residual = np.asarray(targets, dtype=float)
        intercept = float(residual.mean())
        residual = residual - intercept
        candidates = [(col, limit, x[:, col] <= limit) for col in range(x.shape[1])
                      for limit in np.unique(np.quantile(x[:, col], (0.25, 0.5, 0.75)))
                      if x[:, col].min() <= limit < x[:, col].max()]
        stumps = []
        for _ in range(rounds):
            if not candidates:
                break
            def split(candidate):
                col, limit, mask = candidate
                left = float(residual[mask].mean())
                right = float(residual[~mask].mean())
                # Squared-error reduction from a mean-zero residual.
                n_left = int(mask.sum())
                reduction = n_left * left**2 + (len(mask) - n_left) * right**2
                return -reduction, col, limit, left, right
            _, col, limit, left, right = min(map(split, candidates))
            stumps.append((col, limit, rate * left, rate * right))
            residual -= rate * np.where(x[:, col] <= limit, left, right)
        return cls(intercept, tuple(stumps))
