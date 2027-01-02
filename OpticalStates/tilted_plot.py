"""51A. A finite change of feasibility at fixed wave distances."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,green,orange,gray
from tilted import hstar

style(plt)
r=[a for a in read("tilted-data") if float(a["hand"])>=0]
def col(k):
    return [float(z[k]) for z in r]

fig,(a,b)=plt.subplots(1,2,figsize=(11,4),layout="constrained")
a.plot(col("hand"),col("left"),color=orange,lw=2,label="Weaker edge")
a.plot(col("hand"),col("right"),color=blue,lw=2,label="Stronger edge")
a.axhline(0,color=gray,lw=1)
a.axvline(hstar,color=gray,ls=":")
a.set(title="Can every amplitude fit?",xlabel="Absolute phase imbalance",ylabel="Available weight minus required weight")
a.legend(frameon=False)
b.plot([0,hstar,hstar,1],[2,2,3,3],color=green,lw=2)
b.plot(hstar,2,"o",color=green)
b.plot(hstar,3,"o",mfc="white",mec=green)
b.axvline(hstar,color=gray,ls=":",zorder=-1)
b.text(hstar-.02,2.65,"0.67179",ha="right",color=gray)
b.set(title="Three equally spaced questions",ylabel="Least photons for perfect answers",
      xlabel="Absolute phase imbalance",yticks=[2,3],ylim=(1.8,3.2))
fig.savefig(ROOT/"tilted.png",dpi=180)
