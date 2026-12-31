"""45I. Signed fields and the coincidence test for a balanced device."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,style,gray,orange,green,blue,ROOT
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.2,4.4))
rows=read("brightcover-matrix")
for d,k,c,tag in [(-.17,"x",blue,"Left"),(.17,"y",orange,"Right")]:
    v=np.array([float(q[k]) for q in rows])
    v/=sum(v)
    a.bar(np.arange(len(v))+d,v,width=.32,color=c,label=tag)
a.axhline(0,c=gray,lw=.9)
a.set(xticks=[.5,2.5,8.5],xticklabels=["U × 2","W × 2","T × 10"],ylim=(-.13,.3),
      ylabel="Amplitude relative to that port’s total",xlabel="Path group")
a.legend(frameon=False,ncol=2,loc="upper right")
a.set_title("Two paths cancel on the left",loc="left",fontsize=13,weight="bold")
x=np.geomspace(1.e-6,.001,200)
b.plot(x,481*x,color=green,lw=2.7)
for y,c,s in [(.25,orange,"Independent clicks"),(.5,blue,"Two photons")]:
    b.axhline(y,color=c,lw=1.25,ls="--")
    b.text(1.2e-6,1.09*y,s,color=c,fontsize=10)
b.scatter(.0001,.0481,c=green,zorder=3)
b.text(1.4e-5,.051,"4.81% limit",color=green)
b.set(xscale="log",yscale="log",ylim=(.00032,.95),xlabel="Coincidence ceiling per dark setting",
      ylabel="All-open coincidence probability")
b.grid(alpha=.13)
b.set_title("What a quadratic law permits",loc="left",fontsize=13,weight="bold")
fig.tight_layout(pad=1.25,w_pad=2)
fig.savefig(ROOT/"brightcover.png",dpi=180)
