"""Paired two-site mobility and the release-clock edge path for R2A."""

from dataclasses import dataclass, replace
from functools import lru_cache
from math import pi, sqrt
from typing import TYPE_CHECKING

import numpy as np
from scipy.signal import lfilter
from scipy.special import j0

from p3m.migration import StateMigration, slots, timeline
from p3m.traffic import generate, xr_frame_batches
from runs.e3_config import scenario_for

if TYPE_CHECKING:
    from p3m.resync_slot import ResyncTrace

SLOT_MS = 0.5
MEASURE_MS = 20
ANCHOR_OFFSET = 3.0
HYSTERESIS = 1.0
CAP_MS = 320
COHORT_W = (100, 200)
ISD = {"umi": 200, "uma": 500}
REGIME = {"umi": "urban_micro_cg_g1", "uma": "urban_macro_vr_g3"}


@dataclass(frozen=True)
class Cell:
    commit_extension_ms = 0

    size: float = 2.3
    dynamic: float = .041
    bw: float = 1
    overhead: int = 5
    cross: int = 5
    speed: int = 30
    env: str = "umi"
    fps: int = 60
    budget: int = 15
    load: float = .9
    rivals: int = 1
    lead: int = 100
    accuracy: float = .97
    interruption: int = 20
    qout: float = -6
    t310: int = 100
    reestablish: int = 100
    los: bool = False
    burst: int = 0

    @property
    def migration(self):
        return StateMigration(self.size, self.dynamic, self.size * self.dynamic * 50,
                              self.bw, self.overhead, self.burst)

    @property
    def region(self):
        if self.size <= 10 and self.bw == 1 and self.cross <= 10 and self.migration.dirty_mb_s <= 30:
            return "source_anchored"
        return "extended_sensitivity"


@dataclass(frozen=True)
class Plan:
    ho: int
    resume: int
    copy_start: int
    commit: int
    end_break: int
    wrong_mb: float = 0
    copied_mb: float = 0
    rlf: int = 0
    target_out: int = 0
    target_back: int = 0
    reason: str = ""
    safe_until: int | None = None
    state_transfers: tuple = ()
    hint_slot: int | None = None
    rounds: int = 0
    residual_mb: float | None = None
    target_met: bool | None = None
    early_freeze: tuple[int, int] | None = None
    resync: "ResyncTrace | None" = None
    input_transfers: tuple = ()


@lru_cache(maxsize=64)
def base_scenario(env, rivals):
    return scenario_for(dict(regime=REGIME[env], generator="G3", competitors=rivals,
                             axis=None, magnitude=None, clock="release", harq=False))


@lru_cache(maxsize=8)
def pathloss_table(geometry, los):
    distance = np.linspace(10, 500, 9801)
    loss = np.array([geometry.path_loss(d, los) for d in distance])
    return distance, loss


def ar1(innovations, corr, sigma):
    """Stationary Gaussian AR(1) with the first innovation as its prior draw."""
    gain = sqrt(max(0, 1 - corr**2))
    draws = sigma * gain * innovations
    draws[0] = sigma * innovations[0]
    return lfilter([1], [1, -corr], draws)


def first_a3(delta, offset, ttt, earliest, latest, measure):
    """All L3 samples during TTT must satisfy the A3 entering inequality."""
    entered = None
    begin = (earliest + measure - 1) // measure * measure
    for t in range(begin, latest + 1, measure):
        if delta[t] <= offset + HYSTERESIS:
            entered = None
        elif entered is None:
            entered = t
        if entered is not None and t - entered >= ttt:
            return t
    return None


@lru_cache(maxsize=512)
def route_radio(env, speed, rivals, los, seed):
    """Whole-route measurements before the slot scorer crops the episode."""
    g = base_scenario(env, rivals).channel
    velo = speed / 3.6
    measure = slots(MEASURE_MS, SLOT_MS)
    stop_route = 1 + int((ISD[env] - 20) / (velo * MEASURE_MS / 1000))
    x = 10 + np.arange(stop_route) * velo * MEASURE_MS / 1000
    corr = np.exp(-velo * MEASURE_MS / 1000 / g.decorrelation_m[int(not los)])
    spatial_rng = np.random.default_rng(seed + 102039)
    path_x, table = pathloss_table(g, los)
    power = []
    for distance in (x, ISD[env] - x):
        shadow = ar1(spatial_rng.normal(size=len(x)), corr, g.sigma[int(not los)])
        power.append(g.eirp_dbm + g.rx_gain_dbi - np.interp(distance, path_x, table) + shadow)
    coeff = .5  # TS 38.331 filterCoefficient fc4.
    filtered = [lfilter([coeff], [1, coeff - 1], p, zi=[(1 - coeff) * p[0]])[0] for p in power]
    delta = filtered[1] - filtered[0]
    found = np.flatnonzero(delta > ANCHOR_OFFSET + HYSTERESIS)
    if found.size == 0 or found[0] == 0:
        raise ValueError(f"No source-to-target A3 entry on route {env}/{speed}/{seed}")
    route_anchor = int(found[0])
    a3_reference = first_a3(delta, ANCHOR_OFFSET, 40//MEASURE_MS, route_anchor, len(delta)-1, 1)
    if a3_reference is None:
        raise ValueError(f"No sustained nominal A3 on route {env}/{speed}/{seed}")
    return power, delta, route_anchor, a3_reference


@lru_cache(maxsize=512)
def local_radio(env, speed, rivals, los, seed):
    """Find the first genuine A3 entry along the entire realized straight route."""
    g = base_scenario(env, rivals).channel
    velo = speed / 3.6
    measure = slots(MEASURE_MS, SLOT_MS)
    power, delta, route_anchor, a3_reference = route_radio(env, speed, rivals, los, seed)
    # A common 240 ms lead covers the earliest hint and the queue warm-up.
    anchor = slots(240, SLOT_MS) + seed % measure
    # Retain whole-route shadow up to A3 and extend the local crop past every arm.
    relative = np.arange(anchor + slots(1500, SLOT_MS)) - anchor
    sample_at = route_anchor + relative / measure
    if sample_at[0] < 0 or sample_at[-1] > len(delta) - 1:
        raise ValueError(f"A3 entry too near a route endpoint {env}/{speed}/{seed}")
    rp = np.asarray([np.interp(sample_at, np.arange(len(delta)), p) for p in power])
    measured = delta[np.floor(sample_at + 1e-10).astype(int)]
    doppler = velo * g.carrier_ghz * 1e9 / 299_792_458
    dt = SLOT_MS / 1000
    fast_corr = float(j0(2 * pi * doppler * dt))
    fast_rng = np.random.default_rng(seed + 251033)
    fading = []
    for _ in (0, 1):
        draws = fast_rng.normal(size=(2, len(relative)))
        diffuse = ar1(draws[0], fast_corr, 1 / sqrt(2)) + 1j * ar1(draws[1], fast_corr, 1 / sqrt(2))
        k = 10 ** (fast_rng.normal(*g.k_db) / 10) if los else 0
        slope = 2 * pi * doppler * np.cos(fast_rng.uniform(0, pi)) * dt
        direct = sqrt(k) * np.exp(1j * slope * relative)
        fading.append(10 * np.log10(np.maximum(1e-15, abs(direct + diffuse)**2 / (1+k))))
    return anchor, rp, measured, np.asarray(fading), anchor + (a3_reference-route_anchor)*measure


def downlink_capacity(radio, mcs):
    return np.array([radio.capacities(int(m), radio.symbols(t))[radio.prbs]
                     for t, m in enumerate(mcs)], dtype=np.int64)


def cq_trace(geometry, radio, sinr):
    mapped = np.array([-1 if k is None or i < geometry.cqi_floor else min(k, radio.max_mcs)
                       for i, k in enumerate(geometry.cqi_mcs)])
    return mapped[np.searchsorted(geometry.cqi_thresholds, sinr - geometry.sinr_margin_db, side="right")]


@lru_cache(maxsize=256)
def radio_sample(env, speed, rivals, los, load, seed):
    base = base_scenario(env, rivals)
    g, radio = base.channel, base.radio
    anchor, powers, delta, fading, a3_reference = local_radio(env, speed, rivals, los, seed)
    n = powers.shape[1]
    rivals_mcs = tuple(np.asarray(g.build(n, rivals + 1, radio.max_mcs, seed + salt))[:, 1:]
                       for salt in (45431, 85439))
    measure_start = anchor - slots(80, SLOT_MS)
    interval = slice(measure_start, anchor)
    rival_caps = np.array([[downlink_capacity(radio, rows[:, u])[interval].mean()
                            for u in range(rivals)] for rows in rivals_mcs])
    p_bytes = base.traffic.frame_mean * base.traffic.fps * SLOT_MS / 1000
    r_bytes = base.traffic.rival_frame_mean * base.traffic.fps * SLOT_MS / 1000
    mw = 10 ** (powers / 10)
    noise = 10 ** ((-174 + 10 * np.log10(g.prbs * 12 * 30_000) + g.noise_figure_db) / 10)

    def at_load(activity):
        slow = 10 * np.log10(mw / (noise + activity[::-1, None] * mw[::-1]))
        mcs = cq_trace(g, radio, slow + fading)
        return slow, mcs

    def implied(extra):
        per_rival = r_bytes + extra / rivals
        return np.clip((per_rival / np.maximum(rival_caps, 1)).sum(axis=1), 0, 1)

    # Greater offered rival traffic raises activity and lowers source capacity.
    # Bracket the M10 offered-load equation; the CQI steps give a small rounding gap.
    low, high = 0., radio.capacities(radio.max_mcs, 14)[-1] * load
    for _ in range(12):
        mid = (low + high) / 2
        _, mcs = at_load(implied(mid))
        source = np.mean([radio.capacities(int(mcs[0, t]), radio.symbols(t))[-1]
                          for t in range(measure_start, anchor)])
        if source * load >= p_bytes + rivals * r_bytes + mid:
            low = mid
        else:
            high = mid
    slow, mcs = at_load(implied(low))
    capacities = np.asarray([downlink_capacity(radio, site) for site in mcs])
    source = float(capacities[0, interval].mean())
    return anchor, delta, slow, mcs, capacities, rivals_mcs, source, tuple(implied(low)), a3_reference


def first_failure(sinr, qout, timer, start, stop):
    """Declare after a full timer interval continuously below Qout."""
    below = np.flatnonzero(np.diff(np.r_[False, sinr[start:stop] < qout, False]))
    spans = below.reshape(-1, 2)
    return next((int(start + a + timer) for a, b in spans if b-a > timer), stop)


class EpisodeInputs:
    def __init__(self, cell, seed):
        self.cell, self.seed = cell, seed
        base = base_scenario(cell.env, cell.rivals)
        self.model = model = cell.migration
        (self.anchor, self.delta, self.slow, self.mcs, self.capacity, self.rival_mcs,
         self.solo, self.activity, self.reference_ho) = radio_sample(cell.env, cell.speed, cell.rivals, cell.los, cell.load, seed)
        self.limit = self.anchor + slots(CAP_MS, SLOT_MS)
        self.recovery = slots(cell.reestablish, SLOT_MS)
        self.interruption = slots(cell.interruption, SLOT_MS)
        first_copy = slots(model.mb/model.mb_ms, SLOT_MS)
        dirty_round = max(1, slots(model.mb*model.dynamic/model.mb_ms, SLOT_MS))
        self.maximum_commit = self.limit + max(first_copy + 2 * dirty_round,
                                               slots(cell.commit_extension_ms, SLOT_MS))
        self.rlf_watch = self.limit + self.interruption + self.recovery + slots(cell.t310, SLOT_MS)
        # A premature commit can freeze the full state up to the first installed
        # snapshot. After installation the residual is bounded by the dirty set.
        last_change = max(max(self.anchor + first_copy, self.limit) + slots(model.blocking_ms(model.mb), SLOT_MS),
                          self.maximum_commit + slots(model.blocking_ms(model.mb*model.dynamic), SLOT_MS),
                          self.rlf_watch + self.recovery)
        self.ends = tuple(last_change + slots(w, SLOT_MS) + 1 for w in COHORT_W)
        self.start = self.anchor - slots(50, SLOT_MS)
        self.stop = self.ends[-1] + slots(45, SLOT_MS)
        if self.stop >= self.capacity.shape[1]:
            raise ValueError("Mobility trajectory does not cover the full cohort and drain")
        traffic = base.traffic
        # Preserve protected AND rival bitrate, frame jitter and relative size variance.
        ratio = traffic.fps / cell.fps
        traffic = replace(traffic, generator="none", cutover=self.anchor, fps=cell.fps,
                          frame_mean=round(traffic.frame_mean * ratio), frame_sd=round(traffic.frame_sd * ratio),
                          rival_frame_mean=round(traffic.rival_frame_mean * ratio),
                          rival_frame_sd=round(traffic.rival_frame_sd * ratio), deadline=slots(cell.budget, SLOT_MS),
                          offered_stop=self.ends[-1] + traffic.frame_jitter + 1,
                          competitor_stop=self.ends[-1] + traffic.frame_jitter + 1)
        self.scenario = replace(base, traffic=traffic, t0=self.anchor - slots(80, SLOT_MS),
                                score_start=self.start, score_end=self.ends[-1], stop=self.stop)
        from p3m.config import xr_load

        trace = np.zeros((self.stop, cell.rivals + 1), dtype=int)
        trace[:, 0] = self.mcs[0, :self.stop]
        self.scenario, _, self.xr_load, self.attainable = xr_load(self.scenario, trace, cell.load)
        self.traffic = self.scenario.traffic
        from random import Random

        self.batches = tuple(sorted(xr_frame_batches(self.traffic, self.traffic.offered_stop, SLOT_MS, Random(seed))))
        self.releases = np.array([t for t, _ in self.batches])
        self.sizes = np.array([sum(ps) for _, ps in self.batches])
        self.deadlines = self.releases + self.traffic.deadline
        self.windows = tuple((self.start <= self.releases) & (self.releases < end) for end in self.ends)
        self.hint = self.reference_ho - slots(cell.lead, SLOT_MS)
        if not getattr(cell, "explicit_hint_branches", False):
            self.hint_correct = bool(np.random.default_rng(seed + 103001).random() < cell.accuracy)
        fail_a = first_failure(self.slow[0], cell.qout, slots(cell.t310, SLOT_MS), 0, self.rlf_watch)
        self.fail_a = fail_a if fail_a < self.rlf_watch else self.stop
        self._copies = {}
        self._paths = {}
        self._intervals = {}
        self._packets = None

    def a3(self, offset, ttt):
        origin = self.anchor % slots(MEASURE_MS, SLOT_MS)
        entry = first_a3(self.delta[origin:], offset, slots(ttt, SLOT_MS),
                         self.anchor-origin, self.limit-origin, slots(MEASURE_MS, SLOT_MS))
        return None if entry is None else origin + entry

    def radio_interval(self, requested_ho):
        if requested_ho in self._intervals:
            return self._intervals[requested_ho]
        # No-cutover reference stays on A; charge re-establishment on A if needed.
        control = requested_ho == self.stop
        ho = requested_ho if control else min(requested_ho, self.fail_a)
        pre_rlf = self.fail_a < requested_ho
        resume = self.stop if control else min(self.stop, ho + (self.recovery if pre_rlf else self.interruption))
        target_out = self.fail_a if control else first_failure(
            self.slow[1], self.cell.qout, slots(self.cell.t310, SLOT_MS), resume, self.rlf_watch)
        if target_out >= self.rlf_watch:
            target_out = self.stop
        target_back = min(self.stop, target_out + self.recovery)
        count = int(pre_rlf) + int(not control and target_out < self.stop)
        out = ho, resume, count, target_out, target_back
        self._intervals[requested_ho] = out
        return out

    def copy(self, start, round_overhead=0):
        key = start, round_overhead
        if key not in self._copies:
            copy = timeline(self.model, start, self.maximum_commit, self.releases, SLOT_MS,
                            self.cell.fps, round_overhead)
            # Record partial bytes of each R1A round, including rounds discarded at commit.
            done = np.r_[False, np.diff(copy.completed) > 0]
            boundaries = np.flatnonzero(done)
            boundary = np.r_[0, boundaries]
            payload = np.r_[self.model.mb, np.asarray(copy.residual)[boundaries]]
            cumulative = np.r_[0., np.cumsum(payload[:-1])]
            idx = np.searchsorted(boundary, np.arange(len(copy.residual)), side="right") - 1
            elapsed = np.maximum(0, np.arange(len(idx)) - boundary[idx] - round_overhead // 2)
            sent = cumulative[idx] + np.minimum(payload[idx], elapsed * SLOT_MS * self.model.mb_ms)
            self._copies[key] = copy, sent
        return self._copies[key]

    def plan(self, requested_ho, start, commit, reason="", wrong_until=None, safe_until=None):
        ho, resume, rlf, out, back = self.radio_interval(requested_ho)
        copy, sent = self.copy(start)
        residual = copy.residual[commit-start]
        end = commit + slots(self.model.blocking_ms(residual), SLOT_MS)
        wrong = 0 if wrong_until is None else float(self.copy(self.hint)[1][max(0, wrong_until-self.hint)])
        return Plan(ho, resume, start, commit, end, wrong, float(sent[commit-start] + residual + wrong),
                    rlf, out, back, reason, safe_until)

    def control(self):
        ho, resume, rlf, out, back = self.radio_interval(self.stop)
        return Plan(ho, resume, self.stop, self.stop, self.stop, rlf=rlf, target_out=out, target_back=back)

    def edge_departures(self, commit, end, early_freeze=None):
        """Apply half-open G3 breaks on the original release and deadline clocks."""
        key = commit, end, early_freeze
        if key in self._paths:
            return self._paths[key]
        t = self.traffic
        releases = self.releases
        departures = releases.copy()
        breaks = ((commit, end),)
        if early_freeze is not None and early_freeze[0] < early_freeze[1]:
            first, last = early_freeze
            breaks = (((min(first, commit), max(last, end)),) if last >= commit
                      else ((first, last), *breaks))
        for index, (start, finish) in enumerate(breaks):
            pending = departures.copy() if index else releases
            live = pending < self.stop if index else True
            # A frame still in catch-up when another break begins can be held again.
            held = np.flatnonzero(live & (start <= pending) & (pending < finish))
            delay = 0
            latest = finish
            for i in held:
                ready = finish + slots(delay * 1000/t.catchup_fps, SLOT_MS) if t.catchup_fps else finish
                if ready < self.deadlines[i]:
                    departures[i] = ready
                    delay += 1
                    latest = ready
                else:
                    departures[i] = self.stop
            after = live & (pending >= finish)
            departures[after] = np.maximum(departures[after], latest)
        if len(self._paths) >= 4096:
            self._paths.clear()
        self._paths[key] = departures
        return departures

    def ingress(self, plan):
        depart = self.edge_departures(plan.commit, plan.end_break, plan.early_freeze)
        target = self.releases >= plan.commit
        remote = (depart >= plan.ho) != target
        arrival = depart + np.where(target, self.traffic.path_b, self.traffic.path_a)
        arrival += remote * slots(self.cell.cross, SLOT_MS)
        return arrival

    def packets(self):
        if self._packets is None:
            first, _ = generate(self.scenario, self.seed)
            second, _ = generate(self.scenario, self.seed + 83911)
            rival_b = tuple(replace(p, id=p.id + len(first), logical=p.logical + len(first))
                            for p in second if p.ue)
            self._packets = tuple(first), rival_b
        return self._packets
