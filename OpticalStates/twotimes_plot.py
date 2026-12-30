import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import ROOT,style,read,blue,orange,green
style(plt)
r=read("twotimes-data")
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.1),layout="constrained")
z=[v for v in r if v["case"]=="mirror"]
for label,key,c in [("At the chosen time","mod",blue),("Halfway there","half",orange)]:
    a.plot([float(t["interval"])/np.pi for t in z],[float(t[key]) for t in z],c=c,lw=2,label=label)
a.axvline(.5,ls="--",color=green)
a.set(title="A perfect reading hides a full swing",xlabel="Interval in units of π / maximum rate",ylabel="Power modulation",ylim=(-.03,.65))
a.legend(loc="upper center",fontsize=9,frameon=False,ncol=2)
z=[v for v in r if v["case"]=="tilt" and v["arms"]=="4"]
for label,key,c in [("Measured halfway","half",orange),("Upper limit from final time","cap",green)]:
    b.loglog([float(t["parameter"]) for t in z],[float(t[key]) for t in z],"o-",c=c,ms=4,label=label)
b.set(title="Away from the timing ambiguity",xlabel="Size of the incompatible interaction",ylabel="Power modulation")
b.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"twotimes.png",dpi=180)
