import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,blue,orange,green
style(plt)
D=[r for r in read("tickprice-data") if r["gamma"]=="1" and r["phase"]=="free"]
v=lambda k:np.array([float(r[k]) for r in D])
fig,(a,b)=plt.subplots(1,2,figsize=(9.25,3.6),layout="constrained")
a.loglog(v("N"),v("mean"),"o-",color=blue,label="Finite clock",ms=4)
a.loglog(v("N"),v("leading"),"--",color=orange,label="Twice the square root")
a.set_ylabel("Mean generator above floor")
a.set_xlabel("Checks within one time unit")
a.legend(fontsize=8.5,frameon=False)
b.semilogx(v("N"),v("ratio"),"o-",color=blue,ms=4)
b.axhline(1,color=orange,ls="--")
b.set_xlabel("Checks within one time unit")
b.set_ylabel("Finite cost / infinite sequence cost")
for ax in (a,b):
    ax.grid(alpha=.15)
fig.suptitle("The timing cost rises even with a fixed chance of a report",fontsize=13)
fig.savefig(ROOT/"tickprice.png",dpi=155)
