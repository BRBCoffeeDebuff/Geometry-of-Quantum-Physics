import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,style,blue,orange,green,gray,ROOT

style(plt)
fig,axes=plt.subplots(1,2,figsize=(11.6,4.1),layout="constrained")
ax=axes[0]
r=read("onehump-profile")
for n,c in [(8,orange),(2048,blue)]:
    y=[t for t in r if int(t["n"])==n]
    ax.plot([float(t["fraction"]) for t in y],[float(t["q"]) for t in y],
            label=f"{n:,} harmonics",color=c)
ax.axhline(.5,color=gray,ls=":",lw=1)
ax.set(title="Half the light changes path on average",xlabel="Time as a fraction of a period",ylabel="Fraction in the second path",ylim=(-.02,.76))
ax.legend(frameon=False,fontsize=9,loc="lower center")
ax=axes[1]
r=read("onehump-cutoff")
bounds=read("onehump-data")[0]
lo,hi=[float(bounds[x]) for x in ("lower","upper")]
ns=[int(t["n"]) for t in r]
ax.axhspan(lo,hi,color=green,alpha=.35,label="Proved range for the minimum")
ax.axhline(lo,color=green,lw=1)
ax.semilogx(ns,[float(t["cost"]) for t in r],"o-",color=blue,label="Cost of a trial switch",base=2)
ax.set_xticks(ns,[f"{n:,}" for n in ns])
ax.set(title="The cost approaches a certified interval",xlabel="Harmonics used in the angle",ylabel="Dimensionless surface cost")
ax.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"onehump.png",dpi=180)
