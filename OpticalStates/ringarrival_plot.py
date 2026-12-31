import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,blue,orange,green
style(plt)
D=[r for r in read("ringarrival-data") if r["q"]=="0.5" and r["res"]=="512"]
fig,(a,b)=plt.subplots(1,2,figsize=(9.5,3.65),layout="constrained")
x=np.linspace(0,1,400)
for s,col,lab in [(1,blue,"First arm"),(-1,orange,"Second arm")]:
    a.plot(x/4,.25*(1+s*8/17*np.cos(8*np.pi*x)),label=lab,color=col)
a.set_xlabel("Time in periods")
a.set_ylabel("Event density per period")
a.legend(frameon=False,fontsize=9,ncol=2,loc="upper center")
a.set_ylim(0,.475)
for k,col,lab in [("capped",blue,"Bounded mean energy"),("uncapped",orange,"Growing mean energy")]:
    d=[r for r in D if r["kind"]==k]
    v=lambda key:np.array([float(r[key]) for r in d])
    b.loglog(v("miss"),v("TV"),"o-",color=col,ms=4,label=lab)
    if k=="capped":
        b.loglog(v("miss"),.76*v("miss")**(1/6),"--",color=green,label="Sixth-root reference")
b.set_xlabel("Mean interruption miss per launch")
b.set_ylabel("Timing discrepancy")
b.legend(frameon=False,fontsize=8,loc="lower right")
b.set_ylim(.006,.26)
for ax in (a,b):
    ax.grid(alpha=.15)
fig.suptitle("A weak high harmonic can leave a visible timing pattern",fontsize=13)
fig.savefig(ROOT/"ringarrival.png",dpi=155)
