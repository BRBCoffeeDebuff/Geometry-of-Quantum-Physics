import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,orange,green
style(plt)
D=[r for r in read("rotatingdrive-data") if r["m"]=="3" and r["q"]=="0.5"]
v=lambda k:[float(r[k]) for r in D]
fig,(a,b)=plt.subplots(1,2,figsize=(9.4,3.85),layout="constrained")
for key,label,c in [("action","Wave action",blue),("energy","Control energy",green),("rms_omega","RMS frequency",orange)]:
    y=v(key)
    a.loglog(v("ticks"),[z/y[0] for z in y],"o-",ms=4,color=c,label=label)
a.legend(fontsize=9,frameon=False)
a.set_ylabel("Ratio to three-tick value")
b.loglog(v("ticks"),v("TV"),"o-",color=blue,ms=4,label="Exact timing discrepancy")
b.loglog(v("ticks"),v("idle_peak"),"o-",color=green,ms=4,label="Largest idle miss")
b.legend(frameon=False,fontsize=9)
b.set_ylabel("Per launch")
for ax in (a,b):
    ax.set_xticks([3,12,48,192,384],labels=["3","12","48","192","384"])
    ax.grid(alpha=.15)
    ax.set_xlabel("Ticks in the same interval")
fig.suptitle("The faster control costs less wave action and more bandwidth",fontsize=14)
fig.savefig(ROOT/"rotatingdrive.png",dpi=155)
