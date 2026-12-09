"""Replay named schedules through two TCP replicas and a TCP receiver."""

import hashlib
import json
import socket
import struct
import time
from collections import deque
from concurrent.futures import ThreadPoolExecutor
from contextlib import ExitStack
from pathlib import Path


HERE = Path(__file__).resolve().parent
FRAME = struct.Struct("!iB")
COUNT = struct.Struct("!H")
IDS = tuple(6 + 54 * i for i in range(12))


def recv_exact(sock, size):
    buffer = bytearray()
    while len(buffer) < size:
        chunk = sock.recv(size - len(buffer))
        if not chunk:
            raise EOFError("Incomplete TCP message")
        buffer.extend(chunk)
    return bytes(buffer)


def pair(stack):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as listener:
        listener.bind(("127.0.0.1", 0))
        listener.listen()
        sender = stack.enter_context(socket.create_connection(listener.getsockname(), timeout=3))
        receiver, _ = listener.accept()
        stack.enter_context(receiver)
    for sock in (sender, receiver):
        sock.settimeout(3)
        sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
    return sender, receiver


def replicate(server, identity):
    while True:
        n = COUNT.unpack(recv_exact(server, COUNT.size))[0]
        if n == 0:
            return
        frames = [FRAME.unpack(recv_exact(server, FRAME.size)) for _ in range(n)]
        assert all(site == identity for _, site in frames)
        server.sendall(b"".join(FRAME.pack(*frame) for frame in frames))


def receive(server):
    delivered = []
    while True:
        n = COUNT.unpack(recv_exact(server, COUNT.size))[0]
        if n == 0:
            return delivered
        delivered.extend(FRAME.unpack(recv_exact(server, FRAME.size)) for _ in range(n))
        server.sendall(COUNT.pack(n))


def replay(entry):
    case = entry["case"]
    begin, end = case["phase"]
    start_ns = time.perf_counter_ns()
    fifo = deque((seq, 0) for seq in range(-case["backlog"], 0))
    born, log, sent = {}, [], []
    frame_id = 0
    tokens = case["burst"]
    with ExitStack() as stack, ThreadPoolExecutor(max_workers=3) as pool:
        a, a_server = pair(stack)
        b, b_server = pair(stack)
        gate, ue = pair(stack)
        staff = [pool.submit(replicate, server, i) for i, server in enumerate((a_server, b_server))]
        collected = pool.submit(receive, ue)
        for t, capacity in enumerate(case["service"]):
            arrival = case["arrivals"][t] if t < len(case["arrivals"]) else 0
            tokens = min(tokens + case["rate"], case["rate"] + case["burst"])
            assert arrival <= tokens and (t >= len(case["cap"]) or arrival <= case["cap"][t])
            tokens -= arrival
            offered = []
            for offset in range(arrival):
                site = int(t >= end or (t >= begin and offset % 2 == 0))
                offered.append((frame_id, site))
                born[frame_id] = t
                frame_id += 1
            returned = []
            for site, sock in enumerate((a, b)):
                frames = [x for x in offered if x[1] == site]
                if frames:
                    sock.sendall(COUNT.pack(len(frames)) + b"".join(FRAME.pack(*f) for f in frames))
                    returned.extend(FRAME.iter_unpack(recv_exact(sock, len(frames) * FRAME.size)))
            assert sorted(returned) == offered
            fifo.extend(sorted(returned))
            batch = [fifo.popleft() for _ in range(min(capacity, len(fifo)))]
            if batch:
                gate.sendall(COUNT.pack(len(batch)) + b"".join(FRAME.pack(*f) for f in batch))
                assert COUNT.unpack(recv_exact(gate, COUNT.size))[0] == len(batch)
            sent.extend(batch)
            log.extend({
                "id": frame, "site": site, "arrival_slot": born.get(frame), "delivery_slot": t,
                "ack_elapsed_ns": time.perf_counter_ns() - start_ns,
            } for frame, site in batch)
        for sock in (a, b, gate):
            sock.sendall(COUNT.pack(0))
        assert collected.result(timeout=3) == sent
        for job in staff:
            job.result(timeout=3)
    assert [row["id"] for row in log if row["id"] >= 0] + [f for f, _ in fifo if f >= 0] == list(range(frame_id))
    misses = sum(logged["id"] >= 0 and logged["delivery_slot"] - logged["arrival_slot"] >= 8
                 for logged in log) + sum(frame >= 0 for frame, _ in fifo)
    expected = next(r["truth_miss"] for r in entry["scores"] if r["deadline"] == 8)
    assert misses == expected
    return {"case": case["id"], "offered": frame_id, "wire_received": len(sent),
            "misses": misses, "remaining": len(fifo), "events": log}


if __name__ == "__main__":
    raw = HERE / "holdout.jsonl"
    with raw.open("rb") as file:
        raw_hash = hashlib.file_digest(file, "sha256").hexdigest()
    assert raw_hash == (HERE / "holdout.sha256").read_text().split()[0]
    kept = []
    with raw.open(encoding="utf-8") as data:
        for idx, line in enumerate(data):
            if idx in IDS:
                kept.append(replay(json.loads(line)))
    assert [r["case"] for r in kept] == list(IDS)
    out = {
        "raw_sha256": raw_hash, "scope": "TCP loopback, logical service schedule, no RF",
        "cases": len(kept), "offered": sum(x["offered"] for x in kept),
        "frames_received": sum(x["wire_received"] for x in kept),
        "misses_on_logical_clock": sum(x["misses"] for x in kept), "runs": kept,
    }
    with (HERE / "tcp_replay.json").open("x", encoding="utf-8") as file:
        json.dump(out, file)
    print(json.dumps({k: v for k, v in out.items() if k != "runs"}, indent=2))
