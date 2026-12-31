"""Compare counting and reporting for the two-order source."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,style,blue,orange,gray,green,ROOT

style(plt)
a=read("pairmixer-data")
b=read("pairmixer-search")
fig,(ax,bx)=plt.subplots(1,2,figsize=(10.6,3.9),layout="constrained")
for k,col,label in [(0,blue,"Aligned"),(1,green,"Middle shifted by 22.5°"),(3,orange,"Middle shifted by 90°")]:
    r=a[61*k:61*(k+1)]
    ax.plot([np.rad2deg(float(v["rotation"])) for v in r],[100*float(v["error"]) for v in r],label=label,c=col,lw=2)
ax.axhline(100*(.5-6**.5/6),ls=":",color=gray,label="General joint mixer")
ax.set(xlabel="Rotation of three exits (degrees)",ylabel="Mistakes (%)",title="A passive three-port receiver",xlim=(0,60),ylim=(5,52))
ax.legend(frameon=False,fontsize=9)
for key,c,label in [("random",blue,"Random sorters"),("local",orange,"Local search")]:
    v=[s for s in b if s["case"]==key and float(s["middle"])==0.]
    bx.scatter([100*float(s["split"]) for s in v],[100*float(s["error"]) for s in v],
               color=c,s=12 if key=="random" else 26,alpha=.52 if key=="random" else .95,label=label)
bx.scatter([0,100],[100*(.5-6**.5/6)]*2,marker="D",c=green,s=42,label="Two joint mixers")
bx.set(xlabel="Two different exits (%)",ylabel="Mistakes (%)",title="Where the energy went",ylim=(5,52),xlim=(-4,104))
bx.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"pairmixer.png",dpi=180)
