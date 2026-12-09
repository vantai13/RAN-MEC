"""Handover-coupled migration plans evaluated by the shared M10 slot engine."""

from dataclasses import dataclass, replace
from functools import lru_cache
from itertools import product

import numpy as np

from p3m.coupling import static_radio
from p3m.ladder_calibration import (
    BACKGROUND_PROCESSING_MS_PER_MB, UPDATE_HZ, background_sync, edgewarp_transfer, paths,
)
from p3m.ladder_link import iterative_transfers, path_inputs
from p3m.migration import StateMigration, slots
from p3m.mobility import Cell, Plan, SLOT_MS
from p3m.resync_slot import MEASURED_PHASE_MS, REPLAY_MULTIPLIERS, make_plan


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
RADIO = ((3, 0), (3, 40), (4, 40), (5, 100), (3, 80), (3, 160), (3, 256), (3, 320))
TTT_MS = (0, 40, 100, 80, 128, 160, 256, 320)
RADIO_24 = RADIO + tuple(pair for pair in product((3, 4, 5), TTT_MS) if pair not in RADIO)
REF_RULES = ((0, "ready"), (80, "first"), (0, "anchor_timer"))
TRAIN_SEEDS = tuple(range(18000, 18010))
TEST_SEEDS = tuple(range(88000, 88020))
PILOT_SEEDS = (88100, 88101)
BRANCHES = ("correct", "wrong")
GRIDS = {
    "L0": RADIO_24,
    "L1": RADIO_24,
    "L2": tuple((*radio, rounds) for radio, rounds in product(RADIO, (1, 2, 3))),
    "L3": tuple((*radio, target) for radio, target in product(RADIO, (50, 100, 200))),
    "L4": RADIO_24,
    "L1-ew": RADIO_24,
    "REF": tuple((*radio, 20 if radio == (4, 40) and rule == "anchor_timer" else hold, rule)
                 for radio, (hold, rule) in product(RADIO, REF_RULES)),
}
# OPTIONS is the FIX3 copy-based oracle's fixed set and order.
OPTIONS = tuple((arm, knobs) for arm, grid in GRIDS.items() for knobs in grid)
RESYNC_GRID = tuple((*radio, mu) for radio, mu in product(RADIO, REPLAY_MULTIPLIERS))
DEEPFACE_PHASE_ARM = "L5-deepface-phase"
GRIDS.update({"L5": RESYNC_GRID, "L5-coord": RESYNC_GRID, DEEPFACE_PHASE_ARM: RESYNC_GRID})
L5_OPTIONS = tuple(("L5", knobs) for knobs in RESYNC_GRID)
MAIN_OPTIONS = (*OPTIONS, *L5_OPTIONS)
V5_REPLAY_OPTIONS = (*MAIN_OPTIONS, *(("L5-coord", knobs) for knobs in RESYNC_GRID))
REPLAY_OPTIONS = (*V5_REPLAY_OPTIONS, *((DEEPFACE_PHASE_ARM, knobs) for knobs in RESYNC_GRID))
PUBLISHED = ("L0", "L1", "L2", "L3", "L4", "L5")
COPY_ORACLE = "copy-based oracle"
EXTENDED_ORACLE = "extended oracle"


@dataclass(frozen=True)
class LadderCell(Cell):
    commit_extension_ms = 200
    explicit_hint_branches = True
    link_mode = "shared"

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
        common = (self.env in ("uma", "umi") and self.speed in (3, 30, 60)
                  and self.fps in (60, 90) and self.budget in (10, 15, 20)
                  and self.load == .9 and self.qout == -6 and self.t310 == 100
                  and self.reestablish == 100 and not self.los and self.burst == 0
                  and self.overhead == 5 and PROFILES.get(self.profile) == (self.size, self.dynamic)
                  and HINT_ACCURACY.get(self.trace_class) == self.accuracy)
        nominal_class = "misc" if self.speed == 3 else "driving"
        radio = self.rivals, self.interruption
        setup = self.bw, self.cross, self.lead
        nominal = self.trace_class == nominal_class and radio == (1, 20)
        fixed_sensitivity = (self.env, self.speed, self.fps, self.budget) == ("uma", 60, 90, 20)
        panels = {
            "main": nominal and self.bw == 1 and self.cross in (2, 5, 10) and self.lead == 100,
            "link10": fixed_sensitivity and nominal and setup == (10, 10, 100),
            "old_path20": fixed_sensitivity and nominal and setup == (1, 20, 100),
            "hint_sweep": (fixed_sensitivity and self.profile == "carmap54" and radio == (1, 20)
                           and setup[:2] == (1, 10) and self.lead in HINT_LEADS_MS
                           and self.trace_class in ("misc", "train")),
            "radio_stress": (fixed_sensitivity and self.profile == "carmap54" and radio == (4, 50)
                             and setup == (1, 20, 100) and self.trace_class == nominal_class),
        }
        if not common or not panels.get(self.panel, False):
            raise ValueError(f"Cell does not match its manifest panel: {self}")
        if self.family in ("emp", "sim"):
            return f"{self.family}_model_sensitivity"
        return "sourced_profiles" if self.panel == "main" else "extended_sensitivity"


def cell_for(profile, env, speed, fps, budget, cross, **changes):
    trace_class = changes.pop("trace_class", "misc" if speed == 3 else "driving")
    size, dynamic = PROFILES[profile]
    cell = LadderCell(size=size, dynamic=dynamic, profile=profile, env=env, speed=speed, fps=fps,
                      budget=budget, cross=cross, trace_class=trace_class,
                      accuracy=HINT_ACCURACY[trace_class], **changes)
    cell.region  # Validate every manifest entry at construction.
    return cell


def resync_plan(ep, knobs, hint_correct, *, coordinator=False, input_scale=1., phase_ms=None) -> Plan:
    offset, ttt, multiplier = knobs
    requested, ho, event = static_radio(ep, offset, ttt)
    return make_plan(ep, ep.radio_interval(requested), event, multiplier,
                     lambda: cold(ep, requested, event), hint=online_hint(ep, requested, ho),
                     hint_correct=hint_correct, coordinator=coordinator, input_scale=input_scale,
                     phase_ms=phase_ms)


def radio_plan(ep, requested, start, commit, end, reason, copied=0., wrong=0., **details):
    ho, resume, rlf, out, back = ep.radio_interval(requested)
    return Plan(ho, resume, start, commit, end, wrong, copied, rlf, out, back, reason, **details)


def hint_at(ep, ho):
    return ho - slots(ep.cell.lead, SLOT_MS)


def online_hint(ep, requested, ho):
    scheduled = hint_at(ep, requested)
    return scheduled if scheduled < ho else None


def round_overhead(ep):
    return slots(ep.model.overhead_ms, SLOT_MS)


def final_transfer(ep, commit, payload, path_index=0):
    if payload <= 0:
        return ()
    path = paths(ep.cell.family)[path_index]
    return ((commit + int(path.fixed_ms / SLOT_MS), payload, path.rate(ep.cell.bw)),)


def cold(ep, requested, label, path_index=0):
    ho = ep.radio_interval(requested)[0]
    block = paths(ep.cell.family)[path_index].duration(ep.model.mb, ep.cell.bw)
    end = ho + slots(block, SLOT_MS)
    return radio_plan(ep, requested, ho, ho, end, label, ep.model.mb,
                      hint_slot=online_hint(ep, requested, ho), residual_mb=ep.model.mb,
                      state_transfers=final_transfer(ep, ho, ep.model.mb, path_index))


def after_round(ep, start, rounds, earliest=None, threshold_mb=0., overhead=0):
    """Stop at first eligible installed snapshot, querying only current progress."""
    copy, _ = ep.copy(start, overhead)
    begin = 0 if earliest is None else max(0, earliest - start)
    for elapsed in range(begin, len(copy.completed)):
        if copy.completed[elapsed] and (copy.completed[elapsed] >= rounds
                                        or copy.residual[elapsed] <= threshold_mb):
            return start + elapsed
    return ep.maximum_commit


def copy_plan(ep, requested, start, commit, label, wrong_start=None, overhead=None, target_ms=None,
              hint=None):
    ho = ep.radio_interval(requested)[0]
    overhead = round_overhead(ep) if overhead is None else overhead
    copy, sent = ep.copy(start, overhead)
    elapsed = commit - start
    residual = copy.residual[elapsed]
    end = commit + slots(ep.model.blocking_ms(residual), SLOT_MS)
    discarded = iterative_transfers(ep, wrong_start, ho, overhead) if wrong_start is not None else ()
    wrong = sum(part[1] for part in discarded)
    transfers = (*discarded, *iterative_transfers(ep, start, commit, overhead),
                 *final_transfer(ep, commit, residual))
    return radio_plan(ep, requested, start, commit, end, label, float(sent[elapsed] + residual + wrong),
                      wrong, hint_slot=hint, state_transfers=transfers,
                      rounds=copy.completed[elapsed], residual_mb=residual,
                      target_met=None if target_ms is None else (end - start) * SLOT_MS <= target_ms)


@lru_cache(maxsize=None)
def mose_rounds(model, limit_ms):
    """Fig. 5 MD branch at full link, with a worst-case aggregate dirty envelope."""
    limit = slots(limit_ms, SLOT_MS)
    overhead = slots(model.overhead_ms, SLOT_MS)
    iterations = elapsed = 0
    payload = model.mb
    dirty_set = model.mb * model.dynamic
    dirty_per_slot = model.dirty_mb_s * SLOT_MS / 1000
    while payload > 0:
        duration = slots(payload / model.mb_ms, SLOT_MS) + overhead
        elapsed += duration
        residual = min(dirty_set, duration * dirty_per_slot)
        if elapsed + slots(model.blocking_ms(residual), SLOT_MS) > limit:
            break
        iterations += 1
        payload = residual
    return iterations


def hold_and_copy(ep, requested, rule, label, hint_correct, hint_request):
    ho = ep.radio_interval(requested)[0]
    hint = online_hint(ep, hint_request, ho)
    earliest = min(ep.anchor, ho) if rule == "anchor_timer" and ho == requested else ho
    # An early hint starts the same speculative copy in both branches. Correct
    # and wrong continuations diverge only when HO reveals the actual target.
    early_hint = hint is not None and hint < earliest
    start = hint if early_hint and hint_correct else ho if early_hint else earliest
    wrong_start = hint if early_hint and not hint_correct else None
    rounds = 1 if rule == "first" else 3
    threshold = 0. if rule == "first" else 2 * ep.model.mb_ms
    commit = after_round(ep, start, rounds, ho, threshold, round_overhead(ep))
    return copy_plan(ep, requested, start, commit, label, wrong_start, hint=hint)


def arm_plan(ep, arm, knobs, hint_correct):
    """Evaluate a fixed online policy for a realized hint branch."""
    if arm == "L5":
        return resync_plan(ep, knobs, hint_correct)
    if arm in ("L5-coord", DEEPFACE_PHASE_ARM):
        return resync_plan(ep, knobs, hint_correct, coordinator=arm == "L5-coord",
                           phase_ms=MEASURED_PHASE_MS)
    offset, ttt, *extra = knobs
    requested, ho, event = static_radio(ep, offset, ttt)
    if arm == "REF" and extra[1] == "anchor_timer":
        hint_request = requested
        requested = ep.anchor + slots(ttt + extra[0], SLOT_MS)
        event = "rf_recovery" if ep.radio_interval(requested)[0] < requested else "static_wait"
        return hold_and_copy(ep, requested, extra[1], event, hint_correct, hint_request)
    hint = online_hint(ep, requested, ho)
    if arm == "L0":
        return radio_plan(ep, requested, ep.stop, ep.stop, ep.stop, event, hint_slot=hint)
    if arm in ("L1", "L1-ew"):
        return cold(ep, requested, event, int(arm == "L1-ew"))
    if arm == "L2":
        commit = after_round(ep, ho, extra[0], overhead=round_overhead(ep))
        return copy_plan(ep, requested, ho, commit, event, hint=hint)
    if arm == "L3":
        rounds = mose_rounds(ep.model, extra[0])
        if not rounds:
            plan = cold(ep, requested, f"{event}|mose_cold")
            return replace(plan, target_met=(plan.end_break - plan.copy_start) * SLOT_MS <= extra[0])
        overhead = round_overhead(ep)
        commit = after_round(ep, ho, rounds, overhead=overhead)
        return copy_plan(ep, requested, ho, commit, f"{event}|mose_precopy_{rounds}",
                         overhead=overhead, target_ms=extra[0], hint=hint)
    if arm == "L4":
        elapsed = 0 if hint is None else (ho - hint) * SLOT_MS
        cell = ep.cell
        block, copied, wrong = edgewarp_transfer(cell.family, cell.size, cell.dynamic, cell.bw,
                                                 elapsed, hint_correct)
        _, background = background_sync(cell.size, cell.dynamic, UPDATE_HZ[cell.family], cell.bw, elapsed)
        transfers = ()
        if background:
            rate = 1 / (BACKGROUND_PROCESSING_MS_PER_MB + 8 / cell.bw)
            transfers = ((hint, background, rate),)
        residual = copied - background
        use_warp = elapsed > 0 and hint_correct
        transfers += final_transfer(ep, ho, residual, int(use_warp))
        reason = "no_early_hint" if elapsed <= 0 else "two_step" if use_warp else "wrong_hint"
        return radio_plan(ep, requested, ho if hint is None else hint, ho, ho + slots(block, SLOT_MS),
                          f"{event}|{reason}", copied, wrong, hint_slot=hint, residual_mb=residual,
                          state_transfers=transfers)
    if arm == "REF":
        hold, rule = extra
        held = min(ep.limit, requested + slots(hold, SLOT_MS))
        event = "rf_recovery" if ep.radio_interval(held)[0] < held else event
        return hold_and_copy(ep, held, rule, event, hint_correct, requested)
    raise ValueError(arm)


def remote_frame_bytes(ep, plan, window_index):
    """Application frame payload traversing an inter-edge path before expiry."""
    _, _, remote = path_inputs(ep, plan)
    forwarded = remote & ep.windows[window_index]
    return int(ep.sizes[forwarded].sum())
