"""47M. Shared preparation errors versus a bounded-window test."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,style,read,blue,orange,green,gray
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,4.55))
p=read("thermaltolerance-data")
N=[int(r["N"]) for r in p]
a.loglog(N,[float(r["Vmax"]) for r in p],c=blue,lw=2.3,label="Bound from one window")
a.loglog(N,[float(r["shared"]) for r in p],c=orange,lw=2.4,label="Rare shared error")
a.axhline(.001,c=gray,lw=1.4,ls=":",label="Local tolerance")
a.set(xlabel="Number of receivers",ylabel="Fringe visibility",ylim=(.00046,2.))
a.set_title("The contrast can approach the tolerance",loc='left',weight="bold",fontsize=11.7)
a.legend(loc="upper right",frameon=False,fontsize=9.5)
q=read("thermaltolerance-window")
x=np.arange(1,8)
b.bar(x,[float(r["Vmax"]) for r in q],width=.58,color=[blue,blue,green,blue,blue,blue,blue])
b.axhline(np.exp(-2),lw=1.7,c=orange,ls='--',label="Collective preparation")
b.set(xlabel="Half-width of position window",ylabel="Separability bound on visibility",ylim=(0,.43))
b.legend(frameon=False,loc='upper right',fontsize=10)
b.set_title("A narrow or wide window can lose precision",loc='left',weight="bold",fontsize=11.7)
fig.tight_layout(pad=1.45)
fig.savefig(ROOT/"thermaltolerance.png",dpi=180)
