"""Draw the calibrated pair of scales and counterexample with the same mean."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,style,blue,orange,green,ink,gray,ROOT

style(plt)
data = {r["record"]:r for r in read("meter-data")}
fig,(ax,bx) = plt.subplots(1,2,figsize=(11.6,4.8),gridspec_kw={"width_ratios":[1.16,1]})
fig.subplots_adjust(left=.155,right=.975,bottom=.18,top=.78,wspace=.32)
fig.suptitle("Do sensitivity and noise give the same action?",x=.045,ha="left",
             y=.97,fontsize=17,weight="bold")
keys = ["pooled","changed_pool","mixed_total","single80","single35","loss"]
labels = ["Both colors","Double at blue","Read only sum¹","Single, 80%","Single, 35%","Wave, 35%"]
for i,key in enumerate(keys):
    a,b = [float(data[key][k]) for k in ("sensitivity","noise")]
    ax.hlines(i,a,b,color=gray)
    ax.plot(a,i,"o",ms=10,color=blue,label="Sensitivity" if not i else "")
    ax.plot(b,i,"o",ms=5,color=orange,label="Noise" if not i else "")
    ax.text(max(a,b)+.07,i,f"{a:.3f}" if abs(a-b)<1e-8 else f"{a:.3f}   {b:.3f}",
            va="center",size=10)
ax.set(yticks=range(6),yticklabels=labels,ylim=(5.55,-.55),xlim=(0,2.67),
       xlabel="Inferred action in laboratory units")
ax.set_title("A    Compare two estimates",loc="left",weight="bold",pad=12)
ax.legend(frameon=False,ncol=1,loc="upper right",bbox_to_anchor=(.99,.27),fontsize=9)
ax.axvline(1,color=gray,ls=":",lw=.8,zorder=0)
u = np.linspace(0,.5)
bx.plot(u,np.ones_like(u),lw=2.5,color=blue)
for p,c in [(.8,orange),(.35,green)]:
    bx.plot(u,1-p*np.exp(-2*u),lw=2.5,color=c)
    bx.text(.013,1-p+.08,f"Single, {p:.0%}",color=c,size=10)
bx.text(.01,1.035,"Coherent wave, either transmission",color=blue,size=10)
bx.set(xlim=(0,.5),ylim=(.12,1.13),xlabel="Smoothing depth in time units",
       ylabel="Action inferred locally")
bx.set_title("B    Repeat at each depth",loc="left",weight="bold",pad=12)
fig.text(.045,.025,"¹ Double the scale at the higher frequency, then combine both energy readings.",color=gray,size=10)
fig.savefig(ROOT/"meter.png",dpi=180)
