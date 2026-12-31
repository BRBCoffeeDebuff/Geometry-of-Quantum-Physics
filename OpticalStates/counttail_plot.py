import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import blue,orange,green,ROOT,read,style
style(plt)
R=read("counttail-data")
fig,(a,b)=plt.subplots(1,2,figsize=(11.9,4.4),layout="constrained")
for j,c,name in [(1,blue,"One or more"),(2,orange,"Two or more")]:
    r=[x for x in R if x["case"]=="curve" and int(x["threshold"])==j]
    d=np.array([float(x["distance"]) for x in r])
    v=np.array([float(x["check"])-float(x["high_rate"]) for x in r])
    a.plot(d,100*v,color=c,label=name,lw=2.4)
    a.scatter(2,100*v[100],color=c)
a.axhline(0,c=green,lw=1)
a.axvline(2,ls="--",c=green,lw=1)
a.set(xlim=(1.4,2.7),ylim=(-26,23),xlabel="Gaussian separation in noise units",ylabel="Available margin (percentage points)",title="One count test passes, the other fails")
a.legend(loc="upper left",frameon=False)
for x,y,c in [(.04,.84,blue),(.45,1.05,green),(2.4,4.1,orange)]:
    r=[q for q in R if q["case"]=="cap" and float(q["low"])==x]
    b.loglog([int(q["threshold"]) for q in r],[float(q["distance"]) for q in r],
             marker="o",ms=4,color=c,lw=2,label=f"Means {x} and {y}")
b.set(xlabel="Largest count displayed",ylabel="Minimum Gaussian separation",title="Resolving more counts raises the cost")
b.legend(frameon=False,loc="upper left")
fig.savefig(ROOT/"counttail.png",dpi=180)
