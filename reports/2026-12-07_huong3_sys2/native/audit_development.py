"""Independent recount of development packet labels and PRB shares."""
import csv
from collections import Counter
import io
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
T, N, END, DEADLINES = 320_000_000, 368_000_000, 388_000_000, (8, 12, 20)


def run(split):
    manifest = json.loads((ROOT/split/"manifest.json").read_text())
    output = list(map(json.loads,(ROOT/f"scored_{split}.jsonl").read_text().splitlines()))
    assert len(manifest) == len(output)
    result=Counter()
    for row, expected in zip(manifest,output,strict=True):
        assert row["return_code"]==0
        assert all(row[k]==expected[k] for k in ("id","treatment","topology"))
        raw=(ROOT/row["path"]).read_bytes()
        assert sha256(raw).hexdigest()==row["sha256"]
        arrival, finished, radio = {}, {}, Counter()
        for e in csv.DictReader(io.StringIO(raw.decode())):
            kind, time, seq=e["kind"],int(e["t_ns"]),int(e["seq"])
            if kind=="ing" and T<=time<N:
                assert seq not in arrival
                arrival[seq]=time
            elif kind=="rx":
                assert seq not in finished
                finished[seq]=time
            elif kind in {"prb_new","prb_retx"} and T<=time<END:
                radio[f"{e['site']}_{kind}"] += int(e["bytes"])
        assert len(arrival)==expected["eligible"] and arrival
        for d in DEADLINES:
            missed = sum(seq not in finished or finished[seq]-t>d*1_000_000 for seq,t in arrival.items())
            prev=expected["decisions"][str(d)]
            assert missed==prev["miss"]
            assert (Fraction(missed,len(arrival))<=Fraction(1,20))==prev["compliant"]
            result["checked_deadline_labels"]+=1
        assert radio==expected["prb_by_role"]
        result["checked_resource_rows"]+=1
        result["checked_hashes"]+=1
    return dict(result)


if __name__=="__main__":
    print(json.dumps({split:run(split) for split in ("e1","e2")},indent=2))
