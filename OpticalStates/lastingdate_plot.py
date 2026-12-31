import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,blue,orange,green
style(plt)
R=[r for r in read("lastingdate-data") if abs(float(r["q"])-.63212055883)<1.e-8]
fig,(a,b)=plt.subplots(1,2,figsize=(9.85,3.9),layout="constrained")
for k,c,name in [("uniform",green,"Uniform dates"),("exponential",blue,"Exponential dates"),("last",orange,"Final tick only")]:
    D=[r for r in R if r["kind"]==k]
    v=lambda key:np.array([float(r[key]) for r in D])
    b.semilogx(v("N"),v("lower"),color=c,label=name)
    if k=="exponential":
        x=v("N")
        a.fill_between(x,x*v("lower"),x*v("upper"),color=blue,alpha=.22)
        a.loglog(x,x*v("lower"),color=blue,label="Permanent date, lower")
        a.loglog(x,x*v("upper"),"--",color=blue,label="Explicit clock")
        a.loglog(x,2*np.sqrt(x),color=orange,label="Age only, leading cost")
        b.axhline(np.pi*float(D[0]["q"]),ls="--",color="0.5",lw=1)
a.set_ylabel("Mean generator, unit duration")
b.set_ylabel("Lower bound times tick duration")
b.set_ylim(-.12,2.25)
for ax in (a,b):
    ax.set_xlabel("Number of ticks")
    ax.legend(fontsize=8,frameon=False)
    ax.grid(alpha=.15)
fig.suptitle("A permanent date costs more than the age at a known inspection",fontsize=13)
fig.savefig(ROOT/"lastingdate.png",dpi=155)
