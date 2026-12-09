"""Handover-coupled migration plans evaluated by the shared M10 slot engine."""

from dataclasses import dataclass
from functools import lru_cache
from itertools import product

import numpy as np

from p3m.coupling import Evaluation, static_radio
from p3m.ladder_calibration import edgewarp_transfer, paths
from p3m.migration import StateMigration, slots
from p3m.mobility import Cell, COHORT_W, Plan, SLOT_MS


PROFILES = {
    "carmap23": (2.3, .041),
    "carmap43": (4.3, .471),
    "carmap54": (5.4, .573),
    "emp046": (.46, 1.),
    "sim20": (3., .2),
    "sim60": (3., .6),
    "sim100": (3., 1.),
}
HINT_ACCURACY = {"train": .977, "driving": .929, "misc": .924}
HINT_LEADS_MS = (5, 10, 50, 75, 100, 200, 500)
RADIO = ((3, 0), (3, 40), (4, 40), (5, 64), (3, 80), (3, 160), (3, 256), (3, 320))
EXTRAS = {
    "L0": ((),),
    "L1": ((),),
    "L2": ((1,), (2,), (3,)),
    "L3": ((50,), (100,), (200,)),
    "L4": ((),),
    "REF": ((0, "ready"), (80, "ready"), (160, "ready"), (320, "ready"), (80, "first")),
}
TRAIN_SEEDS = tuple(range(18000, 18010))
TEST_SEEDS = tuple(range(88000, 88020))
PILOT_SEEDS = (88100, 88101)
GRIDS = {arm: tuple((*radio, *extra) for radio, extra in product(RADIO, extras))
         for arm, extras in EXTRAS.items()}
PUBLISHED = ("L0", "L1", "L2", "L3", "L4")
OPTIONS = tuple((arm, knobs) for arm, grid in GRIDS.items() for knobs in grid)
COPY_ORACLE = "copy-based oracle"
SENSITIVITY_FAMILIES = {"emp", "sim"}
ORACLE_HOLDS_MS = tuple(range(0, 321, 40))
ORACLE_COMMIT_OFFSETS_MS = (-80, -40, 0, 20, 40, 80, 120, 200)


@dataclass(frozen=True)
class LadderCell(Cell):
    commit_extension_ms = max(max(ORACLE_COMMIT_OFFSETS_MS), *(x[0] for x in EXTRAS["L3"]))

    profile: str = "carmap23"
    trace_class: str = "driving"
    panel: str = "main"

    @property
    def family(self):
        return self.profile.rstrip("0123456789")

    @property
    def migration(self):
        cold_path = paths(self.family)[0]
        return StateMigration(self.size, self.dynamic, self.size * self.dynamic * 50,
                              8 * cold_path.rate(self.bw), cold_path.fixed_ms, self.burst)

    @property
    def region(self):
        if (self.panel == "main" and self.family not in SENSITIVITY_FAMILIES
                and PROFILES[self.profile] == (self.size, self.dynamic)
                and self.bw == 1 and self.cross in (2, 5, 10)
                and self.lead == 100 and self.burst == 0
                and HINT_ACCURACY[self.trace_class] == self.accuracy):
            return "sourced_profiles"
        if self.family in SENSITIVITY_FAMILIES:
            return f"{self.family}_model_sensitivity"
        return "extended_sensitivity"


def cell_for(profile, env, speed, fps, budget, cross, **changes):
    trace_class = changes.pop("trace_class", "misc" if speed == 3 else "driving")
    size, dynamic = PROFILES[profile]
    return LadderCell(size=size, dynamic=dynamic, profile=profile, env=env, speed=speed, fps=fps,
                      budget=budget, cross=cross, trace_class=trace_class,
                      accuracy=HINT_ACCURACY[trace_class], **changes)


def resync_plan(ep, knobs) -> Plan:
    """Reserved runtime interface for ReSync. Keep L5 outside the executable menu."""
    raise NotImplementedError("L5 ReSync is reserved for stage 4")


def radio_plan(ep, requested, start, commit, end, reason, copied=0., wrong=0.):
    ho, resume, rlf, out, back = ep.radio_interval(requested)
    return Plan(ho, resume, start, commit, end, wrong, copied, rlf, out, back, reason)


def cold(ep, requested, label):
    ho = ep.radio_interval(requested)[0]
    end = ho + slots(ep.model.blocking_ms(ep.model.mb), SLOT_MS)
    return radio_plan(ep, requested, ho, ho, end, label, ep.model.mb)


def after_round(ep, start, rounds, earliest=None, threshold_mb=0.):
    """Stop at first eligible installed snapshot, querying only current progress."""
    copy, _ = ep.copy(start)
    begin = 0 if earliest is None else earliest - start
    for elapsed in range(begin, len(copy.completed)):
        if copy.completed[elapsed] and (copy.completed[elapsed] >= rounds
                                        or copy.residual[elapsed] <= threshold_mb):
            return start + elapsed
    return ep.maximum_commit


@lru_cache(maxsize=None)
def mose_rounds(model, limit_ms):
    """MOSE-MD Fig. 5 using an aggregate, worst-case dirty-set transfer model.

    One predump is PreCopy (I=0). Further rounds are iterative PreCopy. Return
    zero if even the predump plus its final stop-and-copy misses the target.
    """
    limit = slots(limit_ms, SLOT_MS)
    iterations = 0
    elapsed = 0
    payload = model.mb
    dirty_set = model.mb * model.dynamic
    dirty_per_slot = model.dirty_mb_s * SLOT_MS / 1000
    while payload > 0:
        duration = slots(payload / model.mb_ms, SLOT_MS)
        elapsed += duration
        residual = min(dirty_set, duration * dirty_per_slot)
        if elapsed + slots(model.blocking_ms(residual), SLOT_MS) > limit:
            break
        iterations += 1
        payload = residual
    return iterations


def hold_and_copy(ep, requested, rule, label):
    ho = ep.radio_interval(requested)[0]
    hint_available = ep.hint < ho
    start = ep.hint if hint_available and ep.hint_correct else ho
    was_wrong = ho if hint_available and not ep.hint_correct else None
    if rule == "first":
        commit = after_round(ep, start, 1, ho)
    else:
        commit = after_round(ep, start, 3, ho, 2 * ep.model.mb_ms)
    return ep.plan(requested, start, commit, label, was_wrong)


def arm_plan(ep, arm, knobs):
    """Evaluate an online arm from its fixed knobs, observed radio and copy events."""
    if arm == "L5":
        return resync_plan(ep, knobs)
    offset, ttt, *extra = knobs
    requested, ho, event = static_radio(ep, offset, ttt)
    if arm == "L0":
        return radio_plan(ep, requested, ep.stop, ep.stop, ep.stop, event)
    if arm == "L1":
        return cold(ep, requested, event)
    if arm == "L2":
        commit = after_round(ep, ho, extra[0])
        return ep.plan(requested, ho, commit, event)
    if arm == "L3":
        rounds = mose_rounds(ep.model, extra[0])
        if not rounds:
            return cold(ep, requested, f"{event}|mose_cold")
        commit = after_round(ep, ho, rounds)
        return ep.plan(requested, ho, commit, f"{event}|mose_precopy_{rounds}")
    if arm == "L4":
        elapsed = (ho - ep.hint) * SLOT_MS
        cell = ep.cell
        block, copied, wrong = edgewarp_transfer(cell.family, cell.size, cell.dynamic, cell.bw,
                                                 elapsed, ep.hint_correct)
        start = min(ho, ep.hint)
        path = "no_early_hint" if elapsed <= 0 else "two_step" if ep.hint_correct else "wrong_hint"
        return radio_plan(ep, requested, start, ho, ho + slots(block, SLOT_MS),
                          f"{event}|{path}", copied, wrong)
    if arm == "REF":
        hold, rule = extra
        return hold_and_copy(ep, min(ep.limit, requested + slots(hold, SLOT_MS)), rule, event)
    raise ValueError(arm)


def remote_frame_bytes(ep, plan, window_index):
    """Application frame payload traversing an inter-edge path before expiry."""
    departures = ep.edge_departures(plan.commit, plan.end_break)
    remote = (departures >= plan.ho) != (ep.releases >= plan.commit)
    forwarded = remote & (departures < ep.stop) & ep.windows[window_index]
    return int(ep.sizes[forwarded].sum())


def oracle_menu(ep):
    """Hold an observable nominal A3 entry and choose the commit with hindsight."""
    for hold in ORACLE_HOLDS_MS:
        requested = ep.anchor + slots(hold, SLOT_MS)
        ho = ep.radio_interval(requested)[0]
        # Same link and state model. The oracle knows the actual target when the
        # A3 entry or mobility hint makes advance preparation possible.
        start = min(ep.anchor, ep.hint, ho)
        for delay in ORACLE_COMMIT_OFFSETS_MS:
            commit = ho + slots(delay, SLOT_MS)
            if start <= commit <= ep.maximum_commit:
                yield (hold, delay), ep.plan(requested, start, commit, "copy-based oracle hold/commit")


def choose_oracle(evaluation: Evaluation, options):
    """Maximize protected frames over all arm plans and the hold/commit menu."""
    if options.keys() != set(OPTIONS):
        raise ValueError("Copy-based oracle requires every arm/knob plan")
    ep = evaluation.ep
    winners = tuple(max(options, key=lambda key: (
        evaluation.score(options[key])[i].met, evaluation.score(options[key])[i].rival_met))
        for i in range(len(COHORT_W)))
    winners = [(key, options[key], evaluation.score(options[key])[i].met)
               for i, key in enumerate(winners)]
    candidates = tuple(oracle_menu(ep))
    pruned = scored = 0
    for knobs, plan in candidates:
        solo = evaluation.solo_met(plan)
        upper = tuple(int(np.count_nonzero(solo & window)) for window in ep.windows)
        if all(bound <= incumbent[2] for bound, incumbent in zip(upper, winners, strict=True)):
            pruned += 1
            continue
        outcomes = evaluation.score(plan)
        scored += 1
        for i, outcome in enumerate(outcomes):
            if outcome.met > upper[i]:
                raise AssertionError(("oracle solo bound violated", ep.seed, knobs, outcome, upper))
            if outcome.met > winners[i][2]:
                winners[i] = ((f"{COPY_ORACLE} menu", knobs), plan, outcome.met)

    comparisons = 0
    min_margin = None
    for plan in options.values():
        for i, outcome in enumerate(evaluation.score(plan)):
            margin = winners[i][2] - outcome.met
            if margin < 0:
                raise AssertionError(("oracle below arm", ep.cell, ep.seed, i, margin))
            min_margin = margin if min_margin is None else min(min_margin, margin)
            comparisons += 1
    return winners, dict(menu=len(candidates), scored=scored, pruned=pruned,
                         comparisons=comparisons, minimum_margin=min_margin)
