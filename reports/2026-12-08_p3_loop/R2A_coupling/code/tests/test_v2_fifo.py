import json

from p3m.config import WORKSPACE
from p3m.sim import FIFO
from p3m.traffic import Packet


def v2():
    file = WORKSPACE.parent / "2026-12-07_huong3_p1/raw.jsonl"
    counters = {"cases": 0, "slots": 0, "misses": 0, "offered": 0, "exact_cases": 0}
    for line in file.open():
        row = json.loads(line)
        queue = FIFO()
        for i in range(row["backlog"]):
            queue.push(Packet(i, i, 0, 1, 0, 0, None, "background"))
        backlog = queue.bytes
        complete, offered = {}, []
        for t, capacity in enumerate(row["actual_service"]):
            n = row["arrivals"][t] if t < len(row["arrivals"]) else 0
            for _ in range(n):
                i = len(offered) + row["backlog"]
                packet = Packet(i, i, 0, 1, t, t, t + row["deadline_slots"] - 1, "new")
                offered.append(packet)
                queue.push(packet)
            queue.consume(capacity, t, 0, complete, None)
            backlog = max(0, backlog + n - capacity)
            assert queue.bytes == backlog
            counters["slots"] += 1
        late = sum(complete.get(p.id, float("inf")) > p.deadline for p in offered)
        assert late == row["actual_misses"] and len(offered) == row["eligible"], row["id"]
        counters["exact_cases"] += 1
        counters["cases"] += 1
        counters["misses"] += late
        counters["offered"] += len(offered)
    return counters


def test_v2_fifo():
    assert v2()["exact_cases"] >= 10
