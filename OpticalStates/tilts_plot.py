"""45B. Compare fixed and varying tilts and repeated counts."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,style,blue,orange,gray,green,ROOT

style(plt)
rows=[r for r in read("tilts-data") if int(r["n"])==256 and 2<=int(r["k"])<=36]
def get(k):
    return np.array([float(q[k]) for q in rows])
fig,(a,b)=plt.subplots(1,2,figsize=(11.4,4.55))
a.plot(get("k"),get("fixed"),".",ms=8,color=orange,label="One tilt")
a.plot(get("k"),np.sqrt(get("square")),"o",ms=4.2,color=blue,label="Random tilts, RMS")
a.axhline(np.sqrt(54/35),ls="--",lw=1,color=gray,label="Proved floor for random tilts")
a.set(xlabel="Oscillations per turn",ylabel="Error multiplier",ylim=(-.2,6.8))
a.legend(ncol=1,frameon=False,fontsize=9,loc="upper left",bbox_to_anchor=(.0,1.025))
a.set_title("The fourth harmonic is hardest to expose",loc="left",weight="bold",fontsize=12)
rs=[r for r in read("tilts-count") if r["repeats"]=="4"]
ind=np.arange(3)
for i,(name,tag,c) in enumerate([("true","Exact for sampled settings",blue),("paired","Two independent batches",green),("reused","Same batch squared",orange)]):
    b.bar(ind+(i-1)*.23,[float(q[name]) for q in rs],.21,label=tag,color=c)
b.set(xticks=ind,xticklabels=["1","3","882,768"],xlabel="Oscillations per turn",ylabel="Mean squared discrepancy",ylim=(-.006,.158))
b.axhline(0,color=gray,lw=.6)
b.legend(loc="upper left",frameon=False,fontsize=9)
b.set_title("Reusing counts exaggerates the error",loc="left",weight="bold",fontsize=12)
for ax in (a,b):ax.grid(axis="y",alpha=.14)
fig.tight_layout(pad=1.2,w_pad=1.7)
fig.savefig(ROOT/"tilts.png",dpi=180)
