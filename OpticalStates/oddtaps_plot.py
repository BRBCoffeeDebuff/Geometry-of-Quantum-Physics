"""46D. A dark zero that cannot supply a physical array probability."""
import numpy as np
from math import gamma
import matplotlib.pyplot as plt
from common import ROOT,style,gray,green,blue,orange,read
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.7,4.8))
u=np.linspace(0,6,240)
for v,col in [(1,blue),(1.5,orange),(2,green)]:
    a.plot(u,np.exp(-u)*u**v/gamma(1+v),c=col,lw=2.5,label=f"Power {v}")
a.set(xlim=(0,6),ylim=(0,.44),xlabel="Squared reference amplitude",ylabel="Quiet probability")
a.set_title("The fractional scan looks plausible",fontsize=12,loc="left",weight="bold")
a.legend(frameon=False,loc="upper right",fontsize=10)
data=read("oddtaps-data")
for v,mark,col in [(1.5,"o",orange),(3.5,"s",blue)]:
    rows=[r for r in data if float(r["power"])==v and int(r["m"]) in (3,5,7,15,31)]
    y=np.array([float(r["event"]) for r in rows])
    x=np.arange(len(y))
    b.plot(x,abs(y),lw=1.,ls="--",color=col,alpha=.65)
    for j in range(len(y)):
        b.scatter(x[j],abs(y[j]),s=58,marker=mark,facecolor=col if y[j]>0 else 'white',
                  linewidths=2,edgecolor=col,zorder=3,label=f"Power {v}" if j==0 else None)
b.set_xticks(x,[str(r["m"]) for r in rows])
b.set_yscale("log")
b.set(xlim=(-.25,4.25),ylim=(2e-24,2e-4),xlabel="Number of taps",ylabel="Absolute value of required probability")
b.text(1.98,2e-6,"Hollow = impossible sign",fontsize=9.7,color=gray)
b.set_title("More taps expose a negative probability",fontsize=11.8,loc="left",weight="bold")
b.legend(loc="lower left",fontsize=10,frameon=False)
for ax in [a,b]:
    ax.grid(alpha=.15)
fig.tight_layout(pad=1.4,w_pad=2)
fig.savefig(ROOT/"oddtaps.png",dpi=180)
