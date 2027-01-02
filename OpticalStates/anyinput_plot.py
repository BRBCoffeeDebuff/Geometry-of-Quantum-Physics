import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,orange,green

style(plt)
D=read("anyinput-data")
fig,axes=plt.subplots(1,2,figsize=(9.6,3.85),layout="constrained")
for m,ax in zip([3,8],axes):
    d = [r for r in D if r["m"]==str(m)]
    v=lambda k:[float(r[k]) for r in d]
    x=v("C")
    ax.plot(x,v("reveal"),c=orange,label="Full reveal or silence",lw=2.2)
    ax.plot(x,v("mask"),c=blue,label="Short lists",lw=2.8)
    ax.plot(x,v("lower"),c=green,label="Lower bound",lw=1.7,ls="--")
    ax.set_xlabel("Remaining interference")
    ax.set_title(f"{m} available paths")
    ax.grid(alpha=.15)
axes[0].axvline(1/3,ls=":",c="gray")
axes[0].set_ylabel("Worst total squared movement")
axes[1].legend(frameon=False,fontsize=9)
fig.suptitle("Which input costs the meter most?",fontsize=14)
fig.savefig(ROOT/"anyinput.png",dpi=155)
