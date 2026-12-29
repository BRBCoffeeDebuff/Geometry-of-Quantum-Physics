"""Visibility near a nearly empty path and the two matched preparations."""
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
from common import ROOT, read, style, blue, orange, green, gray

style(plt)
fig, (a,b) = plt.subplots(1,2,figsize=(10.6,4.4),layout="constrained",width_ratios=(1.18,1))
curves = read("diffusion-curve")
for t, color in zip((0.,.05,.25,1.),(gray,blue,orange,green)):
    pts = [r for r in curves if float(r['t'])==t]
    a.semilogx([float(r["x"]) for r in pts],[float(r["coherence_ratio"]) for r in pts],
               color=color, lw=2.3, label=f"t = {t:g}")
a.legend(frameon=False,loc="center left",bbox_to_anchor=(.01,.62),handlelength=1.4)
a.set(xlabel="Initial share of the weaker path",ylabel="Fraction of initial interference left",
      ylim=(-.02,1.06),xlim=(1e-5,.5))
a.set_xticks([1e-5,1e-4,.001,.01,.1,.5],[".00001",".0001",".001",".01",".1",".5"])
a.minorticks_off()
a.set_title("Weak paths lose contrast first",loc="left",weight="bold",pad=12)
data = [r for r in read("diffusion-data") if float(r['x'])==.05 and float(r['t'])<=2]
for k, label, c in (("mixture_A","A   Two unequal waves",blue),
                    ("mixture_B","B   Balanced wave and poles",orange),
                    ("linear_dephasing","Both under linear dephasing",gray)):
    b.plot([float(r["t"]) for r in data], [float(r[k]) for r in data],
           "o-" if c!=gray else "--", lw=2, ms=5, color=c, label=label)
b.axvline(.25,alpha=.25,color=gray,zorder=-1)
b.annotate("",(.25,.688066),(.25,.604806),arrowprops=dict(arrowstyle="<->",color=gray,lw=1.5))
b.annotate("8.33 points",(.25,.643),xytext=(.68,.68),arrowprops=dict(arrowstyle="-",color=gray))
b.legend(frameon=False,loc="lower left",fontsize=10)
b.set(xlabel="Time in diffusion units",ylabel="Fraction at the plus output",
      xlim=(-.05,2.05),ylim=(.413,.74))
b.set_xticks([0,.25,.5,1,1.5,2])
b.set_title("Two recipes for the same input",loc="left",weight="bold",pad=12)
for ax in (a,b):
    ax.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
    ax.grid(axis="y",alpha=.12)
fig.savefig(ROOT/"diffusion.png",dpi=180)
