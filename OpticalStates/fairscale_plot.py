import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read, ROOT, style, orange, green, blue

style(plt)
D=read("fairscale-data")
fig, axes=plt.subplots(1,2,figsize=(9,3.85),layout="constrained")
for m,ax in zip([3,8],axes):
    for s,c,title in [("biased",orange,"Biased input"), ("balanced",blue,"Equal input"),
                      ("face",green,"Just two paths")]:
        a = [r for r in D if r["test"]==s and r["ports"]==str(m) and r["scale"]=="bend"]
        ax.plot([float(r["leading"]) for r in a],[float(r["gap"]) for r in a],
                color=c, label=title, lw=2,ls="--" if s=="face" else "-")
    ax.set_title(f"{m} available paths")
    ax.set_xlabel("First share in the inserted report")
    ax.grid(alpha=.15)
axes[0].set_ylabel("Staged cost minus direct cost")
axes[1].legend(frameon=False,fontsize=10)
fig.suptitle("A curved recording scale can pass every equal-input test",fontsize=14)
fig.savefig(ROOT/"fairscale.png",dpi=155)
