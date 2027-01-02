"""49T. A continuous crossing and the error of a finite shared cutoff."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,blue,orange,gray,green
from realends import mesh,tensor,projected
from cutprice import positive,PHI
from phaseprice import maps,out
from twodials import quantum
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(10,4.2),layout="constrained")
g=np.deg2rad([6,30])
v,tags=mesh(g)
T=tensor(v,tags)
rho=out(maps()["pair"],0.)
x=np.linspace(-11,11,221)
u=PHI[None,:]+np.deg2rad(x)[:,None]*np.array([1.,.9,.85])[None,:]
a.plot(x,[1000*quantum(rho,h)[-1] for h in u],color=blue,lw=2.5,label="Quantum prediction")
a.scatter(x[::10],[1000*projected(h,g,v,tags,T,positive)[0][-1] for h in u[::10]],s=29,
          facecolor="white",edgecolor=orange,zorder=4,label="Local construction")
a.set(xlabel="Common scan parameter (degrees)",ylabel="Three minuses per 1,000 launches")
a.set_title("All three dials move",weight="bold",fontsize=12)
a.legend(frameon=False,fontsize=9,loc="upper center")
r=read("allangles-direct")
for k,label,c in [("bound","Proved bound",blue),("truncated","Largest held-out error",orange)]:
    b.semilogy([1,4,7],[1e6*max(float(row[k]) for row in r if int(row["depth"])==i) for i in [1,4,7]],
               marker="o",color=c,label=label)
b.set(xticks=[1,4,7],xlabel="Levels retained",ylabel="Error per million launches",ylim=(3,700))
b.set_title("A finite list misses the exact rate",weight="bold",fontsize=12)
b.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"allangles.png",dpi=180)
