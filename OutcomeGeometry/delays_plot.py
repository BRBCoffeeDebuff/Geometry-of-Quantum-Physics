"""Triangular clock samples miss a phase that a second grid can reveal."""
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
from common import ROOT,read,style,blue,orange,green,gray

style(plt)
fig,(a,b,c) = plt.subplots(1,3,figsize=(13.2,4.1),layout="constrained",
                           gridspec_kw={"width_ratios":[1,1.23,1.1]})
for eta,color,title in ((1,orange,"Wave I"),(0,blue,"Wave II")):
    q = [r for r in read("delays-tones") if float(r["eta"])==eta]
    z = [float(r["action_share"]) for r in q]
    a.bar([float(r["k"])+(-.18)*(2*eta-1) for r in q],z,width=.34,color=color,label=title)
    p = [r for r in read("delays-curve") if float(r["eta"])==eta]
    x = [float(r["periods"]) for r in p]
    y = [float(r["distance_sq"]) for r in p]
    b.plot(x,y,color=color,lw=2)
    b.scatter([1/3,2/3],[y[240],y[480]],color=green,s=48,zorder=3)
    q = [r for r in read("delays-data") if float(r["eta"])==eta and float(r["A"])==.25][0]
    bars = [float(q["plus"]),1-float(q["plus"])]
    for j,y in enumerate(bars):
        loc = j+(2*eta-1)*(-.18)
        c.bar(loc,y,width=.34,color=color)
        c.text(loc,y+.012,f"{100*y:.1f}%",ha="center",va="bottom",color=color,fontsize=10)
a.set(xticks=range(1,6),xlabel="Frequency in clock units",ylabel="Share of pulse action",ylim=(0,.88))
a.legend(loc="upper left",frameon=False)
a.set_title("Two different waves",loc="left",weight="bold",pad=12)
b.set(xticks=[0,1/3,2/3,1],xticklabels=["0","⅓","⅔","1"],ylim=(-.04,1.04),xlim=(0,1),
      xlabel="Shift in periods",ylabel="Squared distance in action units")
b.annotate("Matched samples",(.33,.75),(.11,.93),color=green,arrowprops=dict(arrowstyle="-",color=green))
b.axvline(.25,ls=":",lw=1.5,color=gray,zorder=-1)
b.set_title("Same sampled distances",loc="left",weight="bold",pad=12)
c.set(xticks=[0,1],xticklabels=["Forward cycle","Reversed cycle"],ylabel="Plus fraction",
      ylim=(0,.69),xlabel="Quarter-turn test")
c.set_title("Different interference",loc="left",weight="bold",pad=12)
for ax in (a,b,c):
    ax.grid(axis="y",alpha=.12)
    ax.set_axisbelow(True)
for ax in (a,c):
    ax.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
fig.savefig(ROOT/"delays.png",dpi=180)
