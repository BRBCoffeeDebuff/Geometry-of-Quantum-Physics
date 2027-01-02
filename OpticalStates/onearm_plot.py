"""One input family, a spectral line and the resulting count law."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,style,blue,orange,gray,green,ROOT
style(plt)
fig,(ax,bx)=plt.subplots(1,2,figsize=(10,3.65),layout="constrained")
a=read("onearm-circles")
for k,c in enumerate([blue,orange,green,gray]):
    v=[r for r in a if int(r["extra"])==k]
    ax.plot([float(r["radius"]) for r in v],[float(r["first_negative"]) for r in v],
            lw=2,color=c,label="Pure power" if k==0 else f"{k} conjugate pair"+("s" if k>1 else ""))
ax.legend(frameon=False,fontsize=9)
ax.set(xlabel="Radius of overlap circle",ylabel="Amplitude at order −1",title="One forbidden direction",xlim=(0,.45))
a=read("onearm-data")
for i,(name,color,label) in enumerate([("pair",blue,"70 / 30"),("clock",orange,"75 / 25")]):
    v=[r for r in a if r["case"]==name and (name=="pair" or r["orders"].split()[-1]=="0")]
    bx.bar([int(r["orders"].split()[1])+.19*(2*i-1) for r in v],
           [100*float(r["multinomial"]) for r in v],width=.36,label=label,color=color)
bx.legend(frameon=False)
bx.set(xlabel="Order in second port",ylabel="Probability (%)",title="Two orders in the incoming wave",xticks=[0,1,2],ylim=(0,65))
fig.savefig(ROOT/"onearm.png",dpi=180)
