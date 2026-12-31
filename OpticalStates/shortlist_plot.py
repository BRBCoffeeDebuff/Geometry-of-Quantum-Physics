import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,orange

style(plt)
D=read("shortlist-data")
fig,axes=plt.subplots(1,3,figsize=(10,3.8),layout="constrained",sharey=True)
for ax,m in zip(axes,[2,3,8]):
    d = [r for r in D if r["m"]==str(m)]
    v = lambda key:[float(r[key]) for r in d]
    x = v("C")
    ax.plot(x,v("reveal"),color=orange,lw=2.3,label="Full reveal or silence")
    ax.plot(x,v("minimum"),color=blue,lw=2.3,ls="--" if m==2 else "-",label="Least cost")
    ax.scatter([i/(m-1) for i in range(m)],[1/(i+1)-1/m for i in range(m)],color=blue,s=19,zorder=4)
    ax.set_title(f"{m} paths")
    ax.set_xlabel("Remaining interference")
    ax.grid(alpha=.16)
axes[0].legend(frameon=False,fontsize=9)
axes[0].set_ylabel("Total squared movement")
fig.suptitle("With three or more paths a shorter list beats a sudden choice",fontsize=14)
fig.savefig(ROOT/"shortlist.png",dpi=155)
