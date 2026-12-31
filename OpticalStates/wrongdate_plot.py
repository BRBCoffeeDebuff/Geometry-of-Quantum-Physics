import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,blue,orange,green
style(plt)
D=read("wrongdate-data")
fig,(a,b)=plt.subplots(1,2,figsize=(9.8,3.8),layout="constrained")
for k,col,lab in [("scalar",orange,"Fixed display"),("0.95",blue,"95% correct on reports")]:
    d=[r for r in D if r["model"]==k]
    v=lambda key:[float(r[key]) for r in d]
    a.plot(v("N"),v("success"),"o-",color=col,ms=4,label=lab)
    b.plot(v("N"),v("two_tick"),"o-",color=col,ms=4)
    if k=="scalar":
        b.plot(v("N"),v("dishonest_external"),"--",color=green,label="Spurious external bound")
        a.plot(v("N"),1-np.exp(-np.ones(len(d))),"--",color=green,label="External counter")
        b.plot(v("N"),v("angle"),"s--",color=orange,ms=4,label="Fixed display, actual cost")
a.set_ylabel("Correct first dates per launch")
b.set_ylabel("Mean phase or its lower bound")
a.legend(frameon=False,fontsize=8)
b.legend(frameon=False,fontsize=8,loc="center right")
for ax in (a,b):
    ax.grid(alpha=.15)
    ax.set_xlabel("Checks per run")
    ax.set_ylim(-.04,max(.72,ax.get_ylim()[1]))
fig.suptitle("An external counter can make a poor internal clock look accurate",fontsize=13)
fig.savefig(ROOT/"wrongdate.png",dpi=155)
