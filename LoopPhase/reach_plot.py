"""29E. Finite uncertainty and distant setting failure."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT, read, style, ink, gray, green, orange, blue

style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(11.8,4.8),gridspec_kw={"width_ratios":[1.12,1]})
fig.subplots_adjust(left=.08,right=.97,top=.735,bottom=.16,wspace=.34)
fig.text(.027,.912,"How far can a short scan reach?",size=19,weight="bold",color=ink)
fig.text(.027,.835,"Left, an exact limit at the next step. Right, a different test of a plate that reverses phase in the tails.",color=gray)
rows = read("reach-precision")
for h,color in [(1.,orange),(.75,blue),(.5,green)]:
    data = [r for r in rows if float(r["h"])==h]
    y = [100*float(d["endpoint"]) for d in data]
    a.plot(range(1,11),y,marker="o",ms=4,lw=2,color=color)
    a.text(10.2,y[-1],f"h = {h:g}",va="center",color=color)
a.set(xlabel="Number of nonzero shifts tested",ylabel="Largest next dark fraction  (%)",xlim=(.8,12.1),
      ylim=(-3,68),xticks=[1,2,3,4,5,6,7,8,9,10])
a.annotate("4.59%",xy=(3,4.592),xytext=(4,13),color=green,weight="bold",
           arrowprops=dict(arrowstyle="-",color=green))
rows = [r for r in read("reach-tails") if r["nodes"]=="256"]
s = np.array([int(r["S"]) for r in rows])
b.plot(s,[float(r["far"]) for r in rows],color=orange,lw=2,marker="o",ms=4)
b.plot(s,[float(r["scan_upper"]) for r in rows],color=blue,lw=2,marker="o",ms=4)
b.set(xlabel="Distance to phase reversal  (beam widths)",ylabel="Dark fraction  (log scale)",
      yscale="log",ylim=(2.e-20,10.),xlim=(2.8,10.2),xticks=np.arange(3,11))
b.text(6.5,.025,"Distant test",ha="center",color=orange,weight="bold")
b.text(3.1,1.e-11,"Upper bound within\none beam width",color=blue,weight="bold")
for ax in (a,b):
    ax.grid(axis="y",alpha=.14)
fig.savefig(ROOT/"reach.png",dpi=180)
