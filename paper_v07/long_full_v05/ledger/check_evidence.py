"""Check the expanded manuscript's count ledger against saved experiment summaries."""
import argparse
import json
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("reports", type=Path)
args = parser.parse_args()
paper = Path(__file__).resolve().parents[1]
reports = args.reports


def read(stage, filename="summary.json"):
    return json.loads((reports / f"2026-12-07_huong3_{stage}" / filename).read_text())


p4 = read("p4")
assert [(r["split"],r["methods"]["dp"]["true"],r["methods"]["edge"]["true"],
         r["methods"]["ran"]["true"],r["methods"]["joint"]["true"]) for r in p4["splits"]] == [
 ("2/2",0,0,0,0),("3/2",31,38,31,38),("2/3",336,336,336,336),("4/2",40,40,40,40),
 ("3/3",450,450,450,450),("2/4",476,476,476,476),("4/3",476,476,476,476),("3/4",506,516,506,516)]
assert p4["denominator"] == {"contracts":1800,"exact_ratio":1090,"exact_count":1089,"full_certificate":1089,
                             "denominator_only_loss":1,"bound_only_loss":0}
assert p4["denominator_witness"]["worst_ratio"] == [1,36]
frontier = {(r["panel"],r["deadline"],r["kind"],r["budget"]):r for r in p4["frontier"]}
assert [frontier["larger",8,"balanced",n]["true"] for n in (64,128,256,512)] == [281,409,476,488]
assert frontier["larger",8,"balanced",512]["spent"]==476
assert frontier["P1","all","balanced",72]["true"]==520
assert p4["splits"][4]["methods"]["joint"]["bound_reduced"]==17

p5 = read("p5")
assert p5["audit"] == {"packet_labels":1800,"episode_contracts":9600,"independent_bounds":816}
assert [(r["true_approve"],r["violations"]) for r in p5["points"] if r["deadline"]==8] == [
 (212,30),(0,37),(0,52),(4,37),(246,46),(0,43),(64,46),(95,43),
 (260,58),(0,36),(210,48),(211,36),(214,0),(138,48),(278,49),(276,48)]
assert [round(100*r["retained_native"],1) for r in p5["primary"]][:3] == [70.6,94.5,95.8]
assert all(r["false_approve"]==0 and r["full_reference_true"]==474 for r in p5["points"] if r["deadline"]==8)
assert read("p5","calibration.json")["rank"] == 217

p6 = read("p6")
r = p6["modes"]["regular"]
assert (r["cohort_count"],r["scope_split_over_slots"],r["scope_egress_not_same_ms"],
        r["q0_pending_tx"],r["q0_mac_inflight"]) == (5664,1835,5664,61,109)
assert p6["diagnostics"]["radio_pairs_grant_profile_differs"] == 24
assert [(q["compliant"],q["noncompliant"],q["mac_proxy"]["approved_noncompliant"])
        for q in p6["deadline_results_ms"].values()] == [(0,48,14),(21,27,2),(23,25,1)]
assert p6["raw"] == {"regular":48,"probe":48,"bypass":8}

fresh = read("p7_generalization")
keys = ("rows","groups","eligible","reversal","rank_reversal","safe_rank_reversal","safe","unsafe","both",
        "edge_only","ran_only","edge_approvals","ran_approvals","union")
assert [fresh[k] for k in keys] == [4032,576,384,0,25,3,2452,1580,1329,13,413,1342,1742,1755]

for file, anchors in {
 "segmentation.tex":["17 of 672","1.85 percentage","1{,}090","1{,}089","1/36"],
 "extension_results.tex":["25 of 576","384 groups","1{,}742","1{,}580","210 with the cap","278 episodes"],
 "queue_radio.tex":["5{,}664","1{,}835","109 additional","24 of 48","14/48","2/27","1/25"],
}.items():
    text=(paper/"sections"/file).read_text()
    assert all(fragment in text for fragment in anchors), file
print("Evidence and manuscript anchors checked for P4, P5, P6 and P7.")
