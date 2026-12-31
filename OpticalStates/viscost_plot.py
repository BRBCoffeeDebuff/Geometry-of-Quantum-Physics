"""48W. Bounds on noise transfer as the marker interval narrows."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import style,read,ROOT,blue,green
import numpy as np
style(plt)
fig,axes=plt.subplots(1,2,figsize=(11.4,4.6),layout="constrained")
for ax,D in zip(axes,[4,8]):
    t=[r for r in read("viscost-data") if int(r['D'])==D and float(r['width'])<=.25]
    x=1/np.array([float(r["width"]) for r in t])
    for prefix,c,lab in [('total',blue,'Total'),('time',green,'Odd and even')]:
        lo=np.array([float(r[prefix+'_min']) for r in t])
        hi=np.array([float(r[prefix+'_max']) for r in t])
        ax.loglog(x,lo,ls='--',color=c)
        ax.loglog(x,hi,lw=2.3,color=c,label=lab)
        ax.fill_between(x,lo,hi,color=c,alpha=.14)
    ax.set_xticks(x,[str(int(k)) for k in x])
    ax.set_xlabel("Reciprocal width of squared-overlap range")
    ax.set_title(f"At most {D} photons",weight="bold",pad=10)
    ax.legend(frameon=False,fontsize=9)
axes[0].set_ylabel("Error amplification for single probability")
fig.savefig(ROOT/"viscost.png",dpi=180)
