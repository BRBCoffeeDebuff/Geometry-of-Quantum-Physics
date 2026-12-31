"""45O. When a dark gap can be smooth and still exclude every double."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,gray,green,blue,orange,ROOT
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,4.5))
t=np.linspace(.5,1,401)
a.plot(t,(t-.5)**2,c=blue,lw=2.3,label="Endpoint rates alone")
a.plot(t,(2*t-1)/4,c=green,lw=2.3,label="Also dark at the other end")
a.scatter([.8,.8],[.09,.15],c=[blue,green])
a.text(.809,.078,"9%",color=blue)
a.text(.755,.159,"15%",color=green)
a.set(xlabel="Mean of the two bright endpoint rates",ylabel="Minimum average coincidence probability",
      ylim=(-.01,.271))
a.set_title("A one-harmonic response has a floor",loc="left",fontsize=12.5,weight="bold")
a.legend(loc="upper left",frameon=False,fontsize=9.5)
data=read("darkpair-curves")
x=[float(r["x"]) for r in data]
for key,c,l in [("left",blue,"Left"),("right",orange,"Right")]:
    b.plot(x,[float(r[key]) for r in data],lw=2.3,c=c,label=l)
for k,c in [("mean",blue),("other",orange)]:
    b.plot(x,[float(r[k]) for r in data],c=c,ls="--",lw=1.6)
b.set(xlabel="Fraction of power sent left",ylabel="Chance of a click",ylim=(-.04,1.06))
b.set_title("Smooth responses can leave a gap",loc="left",fontsize=12.5,weight="bold")
b.text(.40,.78,"No overlap",ha="center",fontsize=10)
b.annotate("",xy=(.40,.015),xytext=(.40,.76),arrowprops=dict(arrowstyle="->",color=gray))
b.legend(loc="upper center",frameon=False,ncol=2,bbox_to_anchor=(.42,1.025))
for ax in (a,b):
    ax.grid(alpha=.12)
fig.tight_layout(pad=1.1,w_pad=2)
fig.savefig(ROOT/"darkpair.png",dpi=180)
