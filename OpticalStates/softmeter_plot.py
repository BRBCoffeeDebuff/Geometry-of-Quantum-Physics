"""47Q. Read the optimized densities and test a fixed wave as noise varies."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,ROOT,blue,orange,green,gray
from wavecall import density

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,4.4),layout="constrained")
data=read("softmeter-shape")
x=np.array([float(r["q"]) for r in data])
f=density(2)
a.plot(x,[f(q) if q<1 else 0 for q in x],color=orange,label="Confined")
a.plot(x,[float(r["gaussian"]) for r in data],color=green,label="Squeezed")
a.plot(x,[float(r["wave"]) for r in data],color=blue,lw=2.4,label="Shaped for 0.2")
a.set(xlim=(0,1.25),ylim=(0,1.38),xlabel="Distance from center",ylabel="Position density")
a.legend(frameon=False)
a.set_title("A little less weight near the edge",weight="bold",fontsize=13)
data=read("softmeter-noise")
x=np.array([float(r["actual"]) for r in data])
def col(k):
    return 100*np.array([float(r[k]) for r in data])
b.axvline(.2,color=gray,ls=":",lw=1)
b.axhline(0,color=green,lw=2)
for k,c,label in [("confined",orange,"Confined"),("optimized",blue,"Shaped for 0.2")]:
    y=col(k)-col("squeezed")
    b.plot(x,y,color=c,lw=2,label=label)
    b.scatter([.2],[y[39]],s=33,color=c)
b.set(xlim=(0,.45),xlabel="Actual readout noise standard deviation",
      ylabel="Extra errors per 100 starts vs squeezed")
b.legend(frameon=False,loc="upper left")
b.set_title("Noise can reverse the ranking",weight="bold",fontsize=13)
fig.savefig(ROOT/"softmeter.png",dpi=180)
