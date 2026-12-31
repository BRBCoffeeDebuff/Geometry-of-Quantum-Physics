import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,orange,green
style(plt)
R=[r for r in read("softinterval-data") if r["case"]=="scan" and r["eta"]=="0.8"]
fig,(a,b)=plt.subplots(1,2,figsize=(12,4.3),layout="constrained")
for ax in (a,b):
    for key,c,ls,label in [("other",green,":","Gaussian recording"),("reference",blue,"-","Two random endpoints"),
                           ("value",orange,"--","Required lower bound")]:
        if ax is b and key=="other":
            continue
        ax.plot([float(r["d"]) for r in R],[float(r[key]) for r in R],color=c,lw=2.4,ls=ls,label=label)
    ax.set(xscale="log",xlim=(1e-2,1e-14),xlabel="Background probability per gate, decreasing →",
           ylabel="Local overlap cost")
    ax.legend(frameon=False,loc="upper left",fontsize=10)
a.set(yscale="log",title="Same response to every dial setting")
b.set(title="How close can the interval get?",ylim=(0,8))
fig.savefig(ROOT/"softinterval.png",dpi=180)
