import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,style,blue,orange,green,gray,ROOT

style(plt)
fig,axes=plt.subplots(1,2,figsize=(11.4,4.1),layout="constrained")
ax=axes[0]
r=read("cheaploop-time")
for K,c in [(64,orange),(1024,blue),(16384,green)]:
    y=[t for t in r if int(t["K"])==K]
    ax.semilogx([float(t["theta"]) for t in y],[float(t["transfer"]) for t in y],
                label=f"{K:,} harmonics",color=c)
ax.set(title="Each loop redirects half the pulse",xlabel="Angle since the fixed instant (radians)",ylabel="Fraction in the other path")
ax.legend(frameon=False,fontsize=9,loc="upper left")
ax=axes[1]
r=read("cheaploop-data")
for p,c in [(.25,green),(.5,blue),(.9,orange)]:
    y=[t for t in r if float(t["p"])==p]
    xs=[float(t["B"]) for t in y]
    lo=[float(t["lower"]) for t in y]
    hi=[float(t["cost"]) for t in y]
    ax.fill_between(xs,lo,hi,color=c,alpha=.15)
    ax.loglog(xs,lo,ls=":",lw=1.4,color=c)
    ax.loglog(xs,hi,"o-",lw=1.4,ms=4,color=c,label=f"{p:.0%} redirected")
ax.set(title="Attained cost and lower bound",xlabel="Root mean square angular speed",ylabel="Dimensionless surface cost")
ax.legend(frameon=False,fontsize=9,loc="upper right")
fig.savefig(ROOT/"cheaploop.png",dpi=180)
