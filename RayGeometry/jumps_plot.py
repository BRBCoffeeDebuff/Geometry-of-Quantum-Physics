"""Loss with a split path, plus finite-precision stress test."""
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
from common import ROOT, read, style, blue, green, gray, orange

style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(10.2,4.3),layout="constrained")
for n,c in zip((1,2,3,10,50),(gray,orange,blue,green,"#8462ad")):
    lines = [r for r in read("jumps-curve") if int(r["draws"])==n]
    a.plot([float(r["split"]) for r in lines], [float(r["deficit"]) for r in lines],
           lw=2.2,label=f"{n} draw"+("" if n==1 else "s"), color=c)
a.plot(.5,.0732233,"o",color=orange)
a.set(xlabel="Fraction sent to the first subpath",ylabel="Loss in mean plus score",
      ylim=(-.003,.082),xlim=(0,1))
a.set_title("Undoing the split can leave a trace",loc="left",weight="bold",pad=13)
a.legend(frameon=False,loc="center",bbox_to_anchor=(.5,.545),ncol=2,fontsize=9)
a.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
for group,c,t in ((1,blue,"With regrouping tests"),(0,orange,"Without regrouping tests")):
    pts = [r for r in read("jumps-search") if int(r["mesh"])==80 and int(r["grouped_moments"])==group]
    x = [float(r["tolerance"]) for r in pts]
    b.plot(x,[float(r["max_intermediate"]) for r in pts],"-o",color=c,lw=2.2,label=t)
b.set_xscale("symlog",linthresh=.00001)
b.set_xticks([0,.00001,.0001,.001,.01],["0",".00001",".0001",".001",".01"])
b.minorticks_off()
b.set(xlabel="Allowed error in each coherence",ylabel="Largest mass on intermediate shares",
      ylim=(-.04,1.06))
b.set_title("What can hide on a finite grid?",loc="left",weight="bold",pad=13)
b.legend(frameon=False,loc="upper left",bbox_to_anchor=(0,.91),fontsize=10)
b.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
for ax in (a,b):
    ax.grid(axis="y",alpha=.12)
fig.savefig(ROOT/"jumps.png",dpi=180)
