import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,blue,orange,green,gray
style(plt)
D=read("betweenticks-data")
def col(k):
    return np.array([float(a[k]) for a in D])
x=col("t")
fig,ax=plt.subplots(2,1,figsize=(9.7,5.4),height_ratios=[1,1],layout="constrained")
for i,c in enumerate([blue,orange,green,gray]):
    ax[0].plot(x,col("q"+str(i+1)),color=c,lw=2,label="Meter "+str(i+1))
ax[0].set(title="The same pulse, arriving between calibration times",ylabel="Action per meter",ylim=(-.05,1.35))
ax[0].legend(ncol=4,loc="upper center",frameon=False,fontsize=10)
ax[1].plot(x,col("low"),color=blue,lw=2)
ax[1].fill_between(x,0,col("low"),where=col("low")>.05,color=blue,alpha=.1)
ax[1].axhline(.05,color=orange,ls="--",lw=1.7)
ax[1].scatter(np.arange(6)+.5,col("low")[50::100],color=green,zorder=3)
ax[1].text(3,.83,"At least 0.615 at every midpoint",color=green,ha="center",weight="bold")
ax[1].set(ylabel="Sum on dimmest pair",xlabel="Delay in steps",ylim=(-.045,.96))
for a in ax:
    a.set(xlim=(0,6),xticks=np.arange(7))
    a.grid(alpha=.16)
fig.savefig(ROOT/"betweenticks.png",dpi=170)
