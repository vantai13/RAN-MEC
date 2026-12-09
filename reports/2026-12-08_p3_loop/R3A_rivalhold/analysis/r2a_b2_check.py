"""Post-hoc check on the round-2 R2A scoring (Claude, 09/12/2026, first run about 01:45 ad hoc, saved here 02:15).
W200 UMa loss cells of the main control: gain over the incumbent of each baseline and method, cap_fallback count and rival pp.
usage: r2a_b2_check.py <R2A claude_gcp2_methods_scored dir>
"""
import csv
import sys
from pathlib import Path
from statistics import mean

d = Path(sys.argv[1])
cells = [r for r in csv.DictReader(open(d/"claude_r2a_cells.csv")) if r["window_ms"] == "200" and r["env"] == "uma" and r["loss_cell"] == "1"]
fr = {(r["cell"], r["window_ms"], r["arm"]): r for r in csv.DictReader(open(d/"frontier.csv")) if r["scope"] == "attainable"}
print("cells", len(cells))
for arm in ("B1", "B2", "B3A", "B3S", "M_SAFE", "M1"):
    rs = [fr[c["cell"], "200", arm] for c in cells]
    print(arm, "gain vs incumbent", round(mean(float(r["gain"]) for r in rs), 2), "cap_fallback", sum(int(r["cap_fallback"]) for r in rs),
          "rival_pp", round(mean(float(r["competitor_pp"] or 0) for r in rs), 2))
diff = [float(fr[c["cell"], "200", c["selected"]]["gain"]) - float(fr[c["cell"], "200", "B2"]["gain"]) for c in cells]
print("selected method minus B2 per cell:", [round(x, 1) for x in diff], "mean", round(mean(diff), 2))
