"""Plot the predeclared SYS2 validity–coverage panel from scored JSON only."""
import argparse
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

LOOKUP = {
    "fixed_sys1": ("#174b84", "s", "Fixed SYS1"),
    "guarded_2_5": ("#b66000", "v", "Guarded 2 SDU, 5 ms"),
    "joint_primary": ("#287745", "P", "Joint-conformal"),
    "retrospective_valid_lattice": ("#784387", "D", "Valid lattice hindsight"),
    "retrospective_submit_replay": ("#972923", "*", "Stage replay hindsight"),
}


def xy(record):
    counts = record["counts"]
    return 100 * counts["valid"]/counts["issued"], 100 * counts["approved_compliant"]/counts["compliant"]


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--input", type=Path, default=Path("eval01/report.json"))
    cli.add_argument("--output", type=Path, default=Path("frontier_12ms.pdf"))
    args = cli.parse_args()
    data = json.loads(args.input.read_text())["frontier"]
    plt.rcParams.update({"font.size":9, "pdf.fonttype":42, "axes.spines.top":False, "axes.spines.right":False})
    fig, axes = plt.subplots(1,2,figsize=(8.1,3.6),layout="constrained",sharex=True,sharey=True)
    for ax,panel in zip(axes,("heldout","shift"),strict=True):
        rows = {r["arm"]:r for r in data if r["panel"] == panel and r["deadline"] == 12}
        static = list({xy(r) for k,r in rows.items() if k.startswith("static")})
        front = sorted(a for a in static if not any(b!=a and b[0]>=a[0] and b[1]>=a[1] for b in static))
        ax.scatter(*zip(*static),color="#88919e",s=16,label="Static candidates")
        if len(front)>1:
            ax.plot(*zip(*front),lw=1,ls="--",color="#88919e")
        for key,(color,marker,name) in LOOKUP.items():
            record=rows[key]
            a,b=xy(record)
            ax.scatter(a,b,marker=marker,color=color,s=55 if marker!="*" else 100,zorder=3,label=name)
        valid = rows["fixed_sys1"]["counts"]
        title = "Nominal held-out" if panel=="heldout" else "Distribution shift"
        ax.set(title=f"{title} · {valid['episodes']} episodes",xlim=(-3,105),ylim=(-3,101),
               xlabel="Valid among contracts issued (%)")
        ax.axvline(95,color="#566477",ls=":",lw=.9)
        ax.grid(alpha=.22)
    axes[0].set_ylabel("Certified among compliant episodes (%)")
    handles,labels=axes[0].get_legend_handles_labels()
    fig.legend(handles,labels,loc="outside lower center",ncol=3,frameon=False,fontsize=8)
    fig.savefig(args.output)
    fig.savefig(args.output.with_suffix(".png"),dpi=210)


if __name__ == "__main__":
    main()
