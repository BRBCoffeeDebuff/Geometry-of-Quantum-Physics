"""51M. Bounds on errors when the receiver gets the question late."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from math import pi
from common import ROOT,read,style,blue,green,orange,gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.1),layout="constrained")
rows=read("latepair-curve")
x=[float(r["B"]) for r in rows]
for ax,series in [(a,[("early","Two levels, early",green),("late","Two levels, late",blue),
                      ("continuous","Continuous clock, late",gray),("relaxed","Proved floor, late",orange)]),
                  (b,[("flat","Constant weight",gray),("weighted","Weighted mean",blue),
                      ("relaxed","Optimized error profile",orange)])]:
    for k,label,c in series:
        ax.plot(x,[float(r[k]) for r in rows],label=label,color=c,lw=2)
    ax.axvline(pi/2,ls=":",color=gray)
    ax.legend(frameon=False,fontsize=9,loc="upper right")
    ax.set(xlabel="Mean angular frequency × delay")
a.set(title="The question can come too late",ylabel="Average probability of error",ylim=(-.02,.59))
b.set(title="Three ways to use one energy bound",ylabel="Lower bound on average error",yscale="log",ylim=(1.e-9,2))
fig.savefig(ROOT/"latepair.png",dpi=180)
