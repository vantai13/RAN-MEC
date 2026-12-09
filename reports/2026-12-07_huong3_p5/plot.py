"""One paired coverage and risk figure on the common 600-episode panel."""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

root=Path(__file__).resolve().parent
with (root/"coverage.csv").open() as file:
    data=list(csv.DictReader(file))
arms=(("slot","Slot floor","#31598b","o"),
      ("block","Block totals","#666666","s"),
      ("cap","Blocks + cap","#a1482d","^"),
      ("cap_free","Uncharged cap","#248577","D"))
fig,axes=plt.subplots(1,3,figsize=(9.4,2.85))
fig.subplots_adjust(left=.078,right=.987,top=.87,bottom=.29,wspace=.30)
for ax,d in zip(axes,(4,8,12)):
    for arm,label,color,marker in arms:
        rows=sorted((x for x in data if int(x["deadline"])==d and x["method"]==arm),
                    key=lambda x:int(x["bytes"]))
        budgets=[int(r["bytes"]) for r in rows]
        coverage=[100*int(r["true_approve"])/int(r["compliant"]) for r in rows]
        ax.plot(budgets,coverage,marker=marker,color=color,label=label,
                linestyle="--" if arm=="cap_free" else "-",markersize=4)
    ax.axhline(100*int(rows[0]["full_reference_true"])/int(rows[0]["compliant"]),
               color="#444444",linestyle=":",label="Diagnostic full input")
    ax.set(ylim=(-3,102),xticks=(64,80,96,128),xlabel="Message bytes",title=f"{d} ms")
    ax.grid(alpha=.20)
axes[0].set_ylabel("Compliant episodes certified (%)")
handles,labels=axes[0].get_legend_handles_labels()
fig.legend(handles,labels,loc="lower center",bbox_to_anchor=(.5,.01),ncol=5,frameon=False,fontsize=9)
fig.savefig(root/"block_coverage.pdf")
fig.savefig(root/"block_coverage.png",dpi=175)
