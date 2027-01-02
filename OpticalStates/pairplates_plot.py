"""An exact optical circuit and a near miss in a shorter search."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import read,style,ROOT,blue,orange,gray,green
style(plt)
fig,(ax,bx)=plt.subplots(1,2,figsize=(11,3.9),layout="constrained")
v=read("pairplates-controls")
names=["Passive only","Skip first","Skip middle","Skip last","Two, fitted","Three, exact"]
ids=[4,1,2,3,5,0]
y=np.arange(len(names))
for key,shift,col,label in [("fourier",-.18,blue,"Fourier probes"),("whole",.18,green,"Six-phase game")]:
    ax.barh(y+shift,[100*float(v[i][key]) for i in ids],height=.35,color=col,label=label)
ax.set(yticks=y,yticklabels=names,xlim=(0,101),xlabel="Correct whole answers (%)",title="What each phase operation adds")
ax.invert_yaxis()
ax.legend(loc="upper center",bbox_to_anchor=(.5,-.16),frameon=False,ncols=2,fontsize=9)
v=read("pairplates-offsets")
x=[np.rad2deg(float(i["offset"])) for i in v]
for key,c,label in [("fourier",blue,"Fourier probes"),("whole",green,"Six-phase game"),("leakage",orange,"Split on uniform basis")]:
    bx.plot(x,[100*float(i[key]) for i in v],lw=2,label=label,c=c)
bx.set(xlabel="One middle phase error (degrees)",ylabel="Launches (%)",title="Changing one setting",xlim=(-180,180),xticks=[-180,-90,0,90,180],ylim=(-3,104))
bx.legend(fontsize=9,loc="center",frameon=False)
fig.savefig(ROOT/"pairplates.png",dpi=180)
