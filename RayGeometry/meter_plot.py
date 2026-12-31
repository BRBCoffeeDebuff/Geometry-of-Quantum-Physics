"""Three-prior screen and a counterexample from a shortlist."""
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
from common import ROOT, read, style, blue, orange, green, gray

style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(10.4,4.3),layout="constrained")
for m,c,label in (("noisy",orange,"Noisy answer every time"),
                  ("half_reveal",blue,"Certain answer half the time")):
    pts = [r for r in read("meter-curve") if r["meter"]==m]
    x = [float(r["x"]) for r in pts]
    y = [float(r["risk"]) for r in pts]
    a.plot(x,y,color=c,lw=2.3,label=label)
    a.scatter([.1,.5,.9],[y[9],y[49],y[89]],color=c,zorder=3)
a.legend(loc="lower center",frameon=False,fontsize=10)
a.set(xlim=(0,1),ylim=(.28,1),xlabel="Prior chance of path 1",
      ylabel="Fraction of initial squared error left",xticks=[.1,.3,.5,.7,.9])
a.set_title("Balanced inputs hide the difference",loc="left",weight="bold",pad=13)
a.annotate("23.53 points",(.1,.61),(.24,.755),arrowprops=dict(arrowstyle="-",color=gray))
a.annotate("",(.1,.73529),(.1,.5),arrowprops=dict(arrowstyle="<->",color=gray))
pts = [r for r in read("meter-many") if r["report"]=="pair_list"]
x = [int(r["labels"]) for r in pts]
b.plot(x,[float(r["min_one_against_rest"]) for r in pts],"o-",color=green,lw=2,label="One against the rest")
b.plot(x,[float(r["max_pair_gap"]) for r in pts],"o-",color=blue,lw=2,label="Any two paths alone")
b.set(ylim=(-.012,.171),xlabel="Number of possible paths",xticks=x,
      ylabel="Three-prior contrast")
b.legend(loc="center right",bbox_to_anchor=(.98,.31),frameon=False,fontsize=10)
b.set_title("A meter names two candidates",loc="left",weight="bold",pad=13)
for ax in (a,b):
    ax.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
    ax.grid(axis="y",alpha=.12)
fig.savefig(ROOT/"meter.png",dpi=180)
