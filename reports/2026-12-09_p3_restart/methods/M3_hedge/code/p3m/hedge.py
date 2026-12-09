"""Keep the published speculative prefix and choose a continuation at handover."""

from dataclasses import replace

from p3m.coupling import static_radio
from p3m.ladder import after_round, arm_plan, copy_plan, round_overhead

ROUNDS = {"pre1": 1, "pre2": 2, "pre3": 3}


def hedged_plan(ep, arm, knobs, fallback, hint_correct, *, base=None):
    """Select the suffix when HO identifies the true destination.

    The scorer supplies the realized branch and may pass a precomputed base plan.
    With no preceding speculative hint, both branches keep the same base response.
    """
    if arm not in ("L4", "L5") or fallback not in ("cold", "stay", *ROUNDS):
        raise ValueError((arm, fallback))
    if base is None:
        base = arm_plan(ep, arm, knobs, hint_correct)
    if hint_correct or base.hint_slot is None or fallback == "cold":
        return base

    requested, ho, event = static_radio(ep, *knobs[:2])
    discarded = tuple(transfer for transfer in base.state_transfers if transfer[0] < ho)
    available = ho if base.early_freeze is None else max(ho, base.early_freeze[1])
    if fallback == "stay":
        continuation = arm_plan(ep, "L0", knobs[:2], False)
    else:
        overhead = round_overhead(ep)
        commit = after_round(ep, available, ROUNDS[fallback], overhead=overhead)
        continuation = copy_plan(ep, requested, available, commit, event,
                                 overhead=overhead, hint=base.hint_slot)

    observed = base.resync
    if observed is not None:
        # Only the aborted attempt used ReSync. True-target iterative bytes are
        # ordinary state, not ReSync archive or replay traffic.
        observed = replace(observed, archive_mb=0., complete=False)
    return replace(continuation, copied_mb=continuation.copied_mb + base.wrong_mb,
                   wrong_mb=base.wrong_mb, hint_slot=base.hint_slot,
                   reason=f"{event}|hedge_{arm}_{fallback}",
                   state_transfers=(*discarded, *continuation.state_transfers),
                   input_transfers=base.input_transfers, early_freeze=base.early_freeze,
                   resync=observed)
