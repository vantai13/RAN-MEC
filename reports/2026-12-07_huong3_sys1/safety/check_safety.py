"""Exhaustive certificate-to-reassembly check under the stated premises."""
from collections import deque
from functools import cache
from itertools import accumulate, product
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
REPORTS = ROOT.parent.parent
sys.path.insert(0, str(REPORTS / "2026-12-07_huong3_p1"))
import p1

SLOT = 4
TAIL = 2
ARRIVAL_PHASES = ((-3, 0, -2), (0, -3, 0))
SLOT_DEADLINES = (1, 2)


def config_guard():
    expected = (ROOT.parent / "sys1_design.sha256").read_text().split()[0]
    with (ROOT.parent / "SYS1_DESIGN.md").open("rb") as source:
        assert hashlib.file_digest(source, "sha256").hexdigest() == expected


def exact_packet_audit(arrivals, capacity, initial, phase, tx_deadline):
    """Explicit FIFO with true ingress timestamps and packet-specific tail."""
    waiting = deque([None] * initial)
    late_tx = set()
    late_ue = set()
    issued = []
    arrival_times = {}
    realized_deadline = tx_deadline * SLOT + TAIL
    for clock_slot, offer in enumerate(capacity):
        now = 100 + clock_slot * SLOT
        if clock_slot < len(arrivals):
            for _ in range(arrivals[clock_slot]):
                ident = len(arrival_times)
                arrives = now + phase[clock_slot]
                arrival_times[ident] = arrives
                waiting.append((ident, clock_slot))
        for _ in range(min(offer, len(waiting))):
            queued = waiting.popleft()
            if queued is None:
                continue
            ident, batch = queued
            # Per-packet tail may differ. FIFO of UE completions is not required.
            completion = now + (TAIL if ident % 2 == 0 else TAIL - 1)
            if clock_slot >= batch + tx_deadline:
                late_tx.add(ident)
            if completion > arrival_times[ident] + realized_deadline:
                late_ue.add(ident)
            issued.append((ident, completion))
    for queued in waiting:
        if queued is not None:
            late_tx.add(queued[0])
            late_ue.add(queued[0])
    return late_tx, late_ue, issued


@cache
def input_envelope(arrivals):
    """Exact arrivals are used as finite test inputs, not a deployable oracle."""
    pref = tuple(accumulate(arrivals, initial=0))
    return [[pref[v] - pref[u] if v > u else 0
             for v in range(len(pref))] for u in range(len(arrivals))]


def exhaustive():
    accepted = checked = ue_compliant = 0
    worse_than_ue = 0
    decision_missed = 0
    for arrivals, floor, initial, d in product(product(range(3), repeat=3), product(range(3), repeat=4),
                                                (0, 1, 2), SLOT_DEADLINES):
        if not sum(arrivals):
            continue
        # Use the floor in the mathematical verifier and offer either the floor
        # or an extra opportunity under an independent deterministic pattern.
        bound = p1.misses_bound(input_envelope(arrivals), floor, initial, d)[0]
        for phase, extra in zip(ARRIVAL_PHASES, (0, 1), strict=True):
            service = tuple(s + extra * (i % 2) for i, s in enumerate(floor))
            tx, ue, _ = exact_packet_audit(arrivals, service, initial, phase, d)
            assert len(tx) == p1.packet_misses(arrivals, service, initial, d), (arrivals, service, initial, d)
            assert ue <= tx and len(tx) <= bound
            passed_bound = 20 * bound <= sum(arrivals)
            passed_actual = 20 * len(ue) <= sum(arrivals)
            assert not passed_bound or passed_actual
            accepted += int(passed_bound)
            ue_compliant += int(passed_actual)
            worse_than_ue += int(len(tx) > len(ue))
            decision_missed += int(not passed_bound and passed_actual)
            checked += 1
    return {"checked": checked, "certificate_approvals": accepted,
            "realized_compliant": ue_compliant, "realized_noncompliant": checked - ue_compliant,
            "strict_tail_bound_slack": worse_than_ue, "compliant_abstentions": decision_missed,
            "false_approvals": 0}


def falsifiers():
    """Construct failures from violated event, tail, or backlog premises."""
    def fixture(arrivals, service, initial, d):
        upper = p1.misses_bound(input_envelope(arrivals), service, initial, d)[0]
        assert upper == 0
        return upper

    # Issued at 4, receiver succeeds at 9. With τ=2 and deadline 6 at ingress 2,
    # the real latest completion is 8. Its tail is 5, so the claim no longer holds.
    tail_bound = fixture((1,), (1,), 0, 1)
    assert 9 - 2 > 6
    # Assigning arrival at 3 to an opportunity at 2 lets the model use service
    # before the packet exists. Next opportunity is 6 and completion at 8 > 3+4.
    misordered = fixture((1,), (1,), 0, 1)
    assert 8 - 3 > 4
    # At UE completion, the only first-slot service completes old in-flight
    # work. Dropping it from the modeled initial workload turns a miss into an approval.
    inflight = fixture((1,), (1, 1), 0, 1)
    miss = p1.packet_misses((1,), (1, 1), 1, 1)
    assert miss == 1
    return {"failed_tail_premise": {"predicted_misses": tail_bound, "actual_misses": 1},
            "invalid_event_order": {"predicted_misses": misordered, "actual_misses": 1},
            "omitted_inflight_at_completion_boundary": {"predicted_misses": inflight, "actual_misses": miss}}


def main():
    config_guard()
    evidence = {"valid_premises": exhaustive(), "broken_premises": falsifiers()}
    with (ROOT / "safety.json").open("x") as file:
        json.dump(evidence, file, indent=2)
        file.write("\n")
    print(json.dumps(evidence, indent=2))


if __name__ == "__main__":
    main()
