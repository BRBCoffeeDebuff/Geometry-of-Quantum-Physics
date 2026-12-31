import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,style,blue,orange,green,gray,ROOT

style(plt)
fig,axes=plt.subplots(1,2,figsize=(11.8,4.1),layout="constrained")
r=read("morepulses-data")
for ax,name,title in zip(axes,["nine tones","even only"],["Nine occupied tones","Only even tones"]):
    for d,c in [(5,green),(3,blue),(2,orange),(1,gray)]:
        a=[t for t in r if t["name"]==name and int(t["d"])==d]
        ax.axhline(.5+.5*float(a[0]["ceiling"]),color=c,lw=1,ls=":")
        ax.semilogx([int(t["m"]) for t in a],[float(t["success"]) for t in a],"o-",
                    base=2,color=c,ms=4,label=f"{d} levels" if d>1 else "No clock")
    ax.set(ylim=(.475,.93),title=title,xlabel="Pulses in one train",ylabel="Best probability of a correct guess")
axes[0].legend(frameon=False,fontsize=8,ncol=2,loc="lower right",bbox_to_anchor=(1,.075))
axes[1].text(13,.518,"Two levels and no clock agree",fontsize=9,color=gray)
fig.savefig(ROOT/"morepulses.png",dpi=180)
