import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,green,orange
style(plt)
q=read("pinmeter-data")
fig,(a,b)=plt.subplots(1,2,figsize=(11.7,4.4),layout="constrained")
for lab,c,title in [("whole",green,"Whole, monotone"),("split",blue,"80%, 10%, 10%"),("mobius",orange,"Whole, compressed turn")]:
    t=[r for r in q if r["case"]==lab][1::2]
    k=[float(r["cutoff"]) for r in t]
    a.plot(k,[float(r["cost"]) for r in t],"o-",color=c,lw=2,label=title)
    b.plot(k,[float(r["hidden"]) for r in t],"o-",color=c,lw=2,label=title)
for ax in (a,b):
    ax.set_xscale("log",base=2)
    ax.set_xlabel("Control parameter M")
a.set(ylabel="Harmonic filling cost",title="Same reports, very different costs")
b.set(ylabel="Report probability at 90% action",title="Probe between calibrated inputs",ylim=(-.02,1.03))
a.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"pinmeter.png",dpi=180)
