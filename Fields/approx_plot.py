"""Clipped-mode performance and the price of exact endpoint calibration."""
import numpy as np
import matplotlib.pyplot as plt
from regions import ROOT


def read(name):
    return np.genfromtxt(ROOT/f"approx-{name}.csv",delimiter=",",names=True,dtype=None,encoding="utf8")


ink,green,blue,orange = "#172f46","#027665","#405d9d","#b14e23"
plt.rcParams.update({"font.size":11,"axes.spines.top":False,"axes.spines.right":False,
                     "text.color":ink,"xtick.color":ink,"ytick.color":ink,
                     "axes.labelcolor":ink,"axes.edgecolor":ink})
fig,(ax,bx)=plt.subplots(1,2,figsize=(13,6))
fig.subplots_adjust(left=.083,right=.971,bottom=.226,top=.724,wspace=.315)
fig.text(.055,.91,"A closer pulse match takes faster calibration",size=21,weight="bold")
fig.text(.055,.843,"One receiving oscillator   /   Fixed 1% residual area   /   Peak frequency includes both calibration intervals",size=12)
ax.set_title("Closer matches need faster controls",loc="left",size=13,weight="bold",pad=13)
a=read("rates")
b=read("synthesis")
a=a[(a["delta"]==.01)&(a["n"]==128)&(a["S"]<=8)]
for lab,title,color in [("single4","Single Gaussian",green),("mix0","Five components",blue)]:
    z=a[a["label"]==lab]
    peak=[max(b["peak"][(b["label"]==lab)&(b["S"]==s)]) for s in z["S"]]
    ax.loglog(peak,z["error"],"o-",label=title,color=color,lw=2.2)
    ax.scatter(peak[2],z["error"][2],s=115,facecolors="none",edgecolors=color,lw=1.5)
ax.set(xlabel="Peak frequency / resting frequency",ylabel="Error in the two wave components")
ax.legend(frameon=False,loc="lower left",labelcolor=ink)
bx.set_title("Empty line, single Gaussian",loc="left",size=13,weight="bold",pad=13)
a=a[a["label"]=="single4"]
bx.semilogy(a["S"],a["uncalibrated"],"o-",color=orange,lw=2.2,label="Final calibration omitted")
bx.semilogy(a["S"],a["dark"],"o-",color=green,lw=2.2,label="Final calibration included")
bx.set_yticks([.0001,.001,.01,.1,1],["0.01%","0.1%","1%","10%","100%"])
bx.set(ylim=(4.6e-5,1.8),xlabel="Start of taper in stretched time",ylabel="Probability of reporting an excitation")
bx.legend(frameon=False,loc="center right",labelcolor=ink)
for panel in [ax,bx]:
    panel.grid(axis="y",alpha=.2)
    panel.set_axisbelow(True)
fig.text(.055,.06,"Circles outlined on the left mark taper start 4. The schedules use instantaneous frequency jumps. Points are model calculations.",size=10.2)
fig.savefig(ROOT/"approx.png",dpi=150)
