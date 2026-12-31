import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,blue,orange,green,gray
style(plt)
D=read("gainlaw-data")
C=read("gainlaw-close")
def col(d,k):
    return np.array([float(a[k]) for a in d])
fig,ax=plt.subplots(1,2,figsize=(10.4,4.4),layout="constrained")
ax[0].plot(col(D,"q"),col(D,"drift"),lw=2.2,color=blue)
ax[0].axhline(0,ls="--",color=gray,lw=1)
ax[0].scatter([.25,.75],[0,0],c=green,s=42,zorder=4)
ax[0].scatter([.5],[-.0072],c=orange,s=42,zorder=4)
ax[0].text(.5,-.0058,"Missed bias",color=orange,ha="center")
ax[0].text(.5,.001,"Both checks pass",color=green,ha="center")
ax[0].set(title="Three gains, two successful checks",xlabel="Initial power share",ylabel="Mean change in power share",xticks=np.linspace(0,1,5))
for key,c,label in (("flag",orange,"Keep the gain label"),("mean",blue,"Ignore the gain label")):
    ax[1].loglog(col(C,"gap"),col(C,key),color=c,lw=2.2,label=label)
ax[1].set(title="Nearly equal gains can conceal bias",xlabel="Half the separation of two squared gains",ylabel="Absolute discrepancy at half power")
ax[1].legend(frameon=False,fontsize=10,loc="lower right")
for a in ax:
    a.grid(alpha=.15)
fig.savefig(ROOT/"gainlaw.png",dpi=175)
