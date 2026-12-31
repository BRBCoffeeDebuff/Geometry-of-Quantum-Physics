import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,orange,green,gray
style(plt)
data=read("twonulls-data")
fig,(a,b)=plt.subplots(1,2,figsize=(12,4.3),layout="constrained")
for ax,d in [(a,"0.002"),(b,"0.15")]:
    v=[r for r in data if r["case"]=="scan" and r["dark"]==d]
    for key,c,label,ls in [("extra",green,"One setting","--"),("reference",blue,"Wave overlap","-"),
                           ("value",orange,"Two settings, maximum", "-")]:
        ax.plot([float(r["h"]) for r in v],[float(r[key]) for r in v],color=c,
                lw=2.4,label=label,ls=ls)
    ax.axvline(1,ls=":",lw=1,color=gray)
    ax.set(xlabel="Separation of the input amplitudes",ylabel="Overlap",ylim=(0,1.04),
           xlim=(0,2.2),title=f"Background clicks in {100*float(d):g}% of gates")
    ax.legend(frameon=False,loc="lower left",fontsize=10)
fig.savefig(ROOT/"twonulls.png",dpi=180)
