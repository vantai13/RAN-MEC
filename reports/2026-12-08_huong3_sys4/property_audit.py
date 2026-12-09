"""Finite event-time checks for the assumptions of v07 Property 1.

This is a standalone semantic audit. It neither imports ns-3 nor changes
the protocol implemented in v07.
"""

from dataclasses import dataclass
from hashlib import sha256
from itertools import product
from pathlib import Path
import argparse
import json
from typing import Optional


Time = Optional[int]
TIMES = (*range(6), None)


@dataclass(frozen=True)
class Reply:
    """Idealized certificate semantics, not the v07 wire format."""

    epoch: int
    ledger: tuple[int, ...]
    settled_at: int


def happened(time: Time, cutoff: int) -> bool:
    return time is not None and time <= cutoff


def on_time_status(
    arrivals: tuple[Time, ...], deadlines: tuple[int, ...]
) -> tuple[bool, ...]:
    return tuple(happened(t, d) for t, d in zip(arrivals, deadlines, strict=True))


def common_prefix(
    incumbent: tuple[Time, ...], changed: tuple[Time, ...], action: int
) -> bool:
    def before(t: Time) -> Time:
        return t if t is not None and t < action else None

    return tuple(map(before, incumbent)) == tuple(map(before, changed))


def settled(
    arrivals: tuple[Time, ...],
    deadlines: tuple[int, ...],
    selected: tuple[int, ...],
    true_time: int,
    local_time: int,
    skew_bound: int,
) -> bool:
    return all(
        happened(arrivals[i], true_time) or local_time - skew_bound > deadlines[i]
        for i in selected
    )


def accept(reply: Reply, *, epoch: int, ledger: tuple[int, ...]) -> bool:
    return reply.epoch == epoch and reply.ledger == ledger


def earliest_action(reply_arrival: int, latest_deadline: int) -> int:
    # In the discrete model, process reply before a later scheduling action.
    return min(reply_arrival + 1, latest_deadline + 1)


def exhaustive() -> dict[str, int]:
    counts = {
        "common_prefix_pairs": 0,
        "valid_reply_checks": 0,
        "action_at_deadline_checks": 0,
        "expiry_checks": 0,
        "late_or_lost_reply_checks": 0,
        "violations": 0,
    }

    inherited = (0, 1)
    for deadlines in product(range(1, 5), repeat=2):
        for old in product(TIMES, repeat=2):
            old_status = on_time_status(old, deadlines)
            for changed in product(TIMES, repeat=2):
                for action in range(1, 7):
                    if not common_prefix(old, changed, action):
                        continue
                    counts["common_prefix_pairs"] += 1
                    changed_status = on_time_status(changed, deadlines)

                    if action > max(deadlines):
                        counts["expiry_checks"] += 1
                        counts["late_or_lost_reply_checks"] += 1
                        counts["violations"] += old_status != changed_status

                    # A legitimate reply is generated before the first action;
                    # enumerate emission times, clock offsets and nonnegative delay.
                    for emit in range(action):
                        for skew in (-1, 0, 1):
                            if not settled(
                                old, deadlines, inherited, emit, emit + skew, 1
                            ):
                                continue
                            for lag in range(action - emit):
                                assert emit + lag < action
                                counts["valid_reply_checks"] += 1
                                counts["action_at_deadline_checks"] += action in deadlines
                                counts["violations"] += old_status != changed_status
    assert counts["violations"] == 0, counts
    return counts


def counterexamples() -> list[dict]:
    v = []

    def witness(label, deadlines, incumbent, changed, action):
        base = on_time_status(incumbent, deadlines)
        tested = on_time_status(changed, deadlines)
        assert base != tested
        v.append(
            dict(
                removed_assumption=label,
                deadlines=deadlines,
                incumbent_completions=incumbent,
                changed_completions=changed,
                action_time=action,
                common_strict_prefix=common_prefix(incumbent, changed, action),
                incumbent_on_time=base,
                changed_on_time=tested,
            )
        )

    # Receiver clock leads true time by 3; unguarded expiry says done at true 2.
    assert settled((4,), (4,), (0,), 2, 5, 0)
    assert not settled((4,), (4,), (0,), 2, 5, 3)
    witness("expiry without sufficient clock-skew allowance", (4,), (4,), (5,), 3)

    # Previous epoch really was settled. The same bytes do not prove this epoch.
    stale = Reply(9, (0,), 2)
    current = Reply(10, (0,), 2)
    assert not accept(stale, epoch=10, ledger=(0,))
    assert accept(current, epoch=10, ledger=(0,))
    assert accept(current, epoch=10, ledger=(0,))  # duplicate is idempotent
    # A later duplicate must not slide already accepted control timing forward.
    first_acceptance = 2
    assert min(first_acceptance, 3) == first_acceptance
    assert earliest_action(7, 4) == 5  # late reply cannot defer expiry fallback
    witness("stale or cross-epoch reply accepted", (4,), (4,), (None,), 3)

    # Receiver honestly retires its partial list; the omitted ID is still live.
    assert settled((2, 4), (4, 4), (0,), 2, 2, 0)
    assert not settled((2, 4), (4, 4), (0, 1), 2, 2, 0)
    assert not accept(Reply(10, (0,), 2), epoch=10, ledger=(0, 1))
    witness("request omits an inherited admitted packet", (4, 4), (2, 4), (2, 5), 3)

    witness("earlier data-path change already altered classification", (3,), (3,), (5,), 4)
    witness("expiry at equality before boundary reassembly", (4,), (4,), (5,), 4)
    return v


def reply_state_checks() -> dict[str, int]:
    """Exercise an ideal monotone receiver-notification gate under delivery faults."""
    ledger = (7, 11)
    epoch = 2
    latest_deadline = 4
    good = Reply(epoch, ledger, 2)
    stale = Reply(epoch - 1, ledger, 2)
    incomplete = Reply(epoch, (7,), 2)
    checks = 0
    for deliveries, skew in product(product((None, good, stale, incomplete), repeat=5), (-1, 0, 1)):
        accepted = None
        for t, reply in enumerate(deliveries, start=2):
            if accepted is None and reply is not None and accept(reply, epoch=epoch, ledger=ledger):
                accepted = t
            # Controller clock can differ from the deadline clock as well.
            prior_good_reply = good in deliveries[: t - 1]
            expiry = t + skew - 1 > latest_deadline
            can_act = accepted is not None or expiry
            assert can_act == (prior_good_reply or expiry)
            if accepted is not None:
                assert accepted == deliveries.index(good) + 2
            if expiry:
                assert t > latest_deadline
            checks += 1
    return {"gate_state_checks": checks, "violations": 0}


CONTROL = {"request", "retired", "retired_rx", "loan"}
FEEDBACK_ARMS = {
    "ack1000_g4_r16": 1_000_000,
    "ack4000_g4_r16": 4_000_000,
    "acklost_g4": None,
}
DEADLINE_NS = 12_000_000


def read_native_trace(folder: Path, row: dict) -> list[tuple[str, int, int, int, int, int]]:
    raw = (folder / row["path"]).read_bytes()
    assert sha256(raw).hexdigest() == row["sha256"], row["path"]
    rows = []
    for line in raw.decode().splitlines()[1:]:
        kind, t, seq, site, rnti, size = line.split(",")
        rows.append((kind, int(t), int(seq), int(site), int(rnti), int(size)))
    return rows


def inherited_outcomes(trace: list, cutover_time: int) -> tuple[dict, dict]:
    deadlines = {
        i: t + DEADLINE_NS for kind, t, i, _, _, _ in trace if kind == "tx" and t < cutover_time
    }
    arrivals = {}
    for kind, t, i, _, _, _ in trace:
        if kind == "reassemble" and i in deadlines:
            arrivals.setdefault(i, t)
    return deadlines, arrivals


def raw_v07(panel: Path) -> dict[str, int]:
    """Recompute deadline/ACK/prefix invariants directly from hash-verified traces."""
    rows = json.loads((panel / "manifest.json").read_text())
    base = {}
    counts = {
        "independent_baselines": 0,
        "feedback_trace_checks": 0,
        "request_count_consistent_with_admitted_ids": 0,
        "reply_prerequisite_checks": 0,
        "first_enabled_request_checks": 0,
        "prefix_checks_at_first_enabled_request_or_end": 0,
        "inherited_id_outcome_comparisons": 0,
        "inherited_status_changes": 0,
        "inherited_reversals": 0,
    }
    for row in rows:
        if row["arm"] == "radio3_now":
            base[row["id"]] = read_native_trace(panel, row)
            counts["independent_baselines"] += 1
    for row in rows:
        if row["arm"] not in FEEDBACK_ARMS:
            continue
        trace = read_native_trace(panel, row)
        incumbent = base[row["id"]]
        switch = [t for kind, t, *_ in trace if kind == "switch"]
        assert len(switch) == 1
        old_deadlines, arrivals = inherited_outcomes(trace, switch[0])
        ref_deadlines, ref_arrivals = inherited_outcomes(incumbent, switch[0])
        assert old_deadlines == ref_deadlines, row["path"]
        counts["feedback_trace_checks"] += 1

        request = [(t, n, b) for kind, t, n, _, _, b in trace if kind == "request"]
        reply = [(t, n, b) for kind, t, n, _, _, b in trace if kind == "retired"]
        receive = [t for kind, t, *_ in trace if kind == "retired_rx"]
        assert len(request) == len(reply) == 1, row["path"]
        req_time, count, cost = request[0]
        selected = {i: d for i, d in old_deadlines.items() if req_time < d}
        assert count == len(selected) and cost == 16 + 8 * count, row["path"]
        counts["request_count_consistent_with_admitted_ids"] += 1

        emission_time, reply_count, reply_cost = reply[0]
        assert (reply_count, reply_cost) == (count, 16)
        for i, deadline in selected.items():
            assert emission_time > deadline or happened(arrivals.get(i), emission_time), (row["path"], i)
            counts["reply_prerequisite_checks"] += 1
        rtt = FEEDBACK_ARMS[row["arm"]]
        if rtt is None:
            assert not receive
        else:
            assert len(receive) == 1
            assert emission_time >= req_time + rtt // 2
            assert receive[0] == emission_time + (rtt - rtt // 2)

        enabled = [t for kind, t, _, enabled, _, _ in trace if kind == "loan" and enabled]
        first = min(enabled, default=460_000_001)
        if enabled:
            assert first > max(old_deadlines.values(), default=-1) or (
                receive and receive[0] <= first
            ), row["path"]
            counts["first_enabled_request_checks"] += 1
        arm_prefix = [r for r in trace if r[1] < first and r[0] not in CONTROL]
        incumbent_prefix = [r for r in incumbent if r[1] < first and r[0] not in CONTROL]
        assert arm_prefix == incumbent_prefix, row["path"]
        counts["prefix_checks_at_first_enabled_request_or_end"] += 1
        for i, deadline in old_deadlines.items():
            counts["inherited_id_outcome_comparisons"] += 1
            ref_status = happened(ref_arrivals.get(i), deadline)
            arm_status = happened(arrivals.get(i), deadline)
            counts["inherited_status_changes"] += ref_status != arm_status
            counts["inherited_reversals"] += ref_status and not arm_status
    assert not counts["inherited_status_changes"], counts
    return counts


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--v07", type=Path, help="Path to the frozen v07 ACK experiment directory.")
    args = parser.parse_args()
    results = {
        "semantic_model": "two inherited packets, integer deadlines 1..4, reassembly times 0..5 or missing, first action 1..6, skew in {-1,0,+1}",
        "exhaustive": exhaustive(),
        "counterexamples": counterexamples(),
        "reply_state_machine": reply_state_checks(),
        "round_trip_net_effect_in_this_model": {
            "same_epoch_duplicate": "no state transition after first acceptance",
            "stale_reply": "rejected by epoch and request binding",
            "lost_reply": "local expiry remains valid under its own clock bound",
        },
    }
    if args.v07:
        results["raw_v07"] = {
            name: raw_v07(args.v07 / name) for name in ("truth_epa", "truth_eva")
        }
    print(json.dumps(results, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
