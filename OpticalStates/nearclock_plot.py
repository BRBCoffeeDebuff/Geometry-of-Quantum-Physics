"""51S. Distinguish a concentration guarantee from a recurrence experiment."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,blue,green,orange,gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.5,4),layout="constrained")
rows=read("nearclock-curve")
for k,col,lab in [("close",blue,"At most 10.5% errors"),("loose",orange,"At most 12% errors")]:
    a.semilogx([int(r["K"]) for r in rows],[100*float(r[k]) for r in rows],lw=2,color=col,label=lab)
a.set(title="How many frequencies can lie far away?",xlabel="Hidden cycles",ylabel="Maximum mass outside ±0.1 (%)",ylim=(-2,100))
a.legend(frameon=False,fontsize=9,loc="center right")
k=np.arange(0,150001,100)
b.plot(k/1.e3,np.ones_like(k),lw=2,color=blue,label="Exact ladder")
b.plot(k/1.e3,np.sinc(k*1.e-5)**2,lw=2,color=orange,label="Narrow continuous bands")
b.set(title="Same dial readings, different returns",xlabel="Thousands of complete turns",ylabel="Squared overlap with initial wave",ylim=(-.05,1.1))
b.legend(frameon=False,fontsize=9,loc="center right")
fig.savefig(ROOT/"nearclock.png",dpi=180)
