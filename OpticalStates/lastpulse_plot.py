import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,style,blue,orange,green,gray,ROOT
style(plt)
fig,axes=plt.subplots(1,2,figsize=(11.7,4.25),layout="constrained")
r=read("lastpulse-data")
for ax,name,title in zip(axes,["nine","biased"],["Nine tones, zero average shift","Three tones with a drift"]):
    z=[t for t in r if t["name"]==name and int(t["m"])<=4096]
    for key,label,c in [("local","Normalize each step",orange),("perron","Plan for long survival",green),
                        ("phase","Same tones, changed signs",blue)]:
        ax.semilogx([int(t["m"]) for t in z],[float(t[key]) for t in z],"o-",ms=3.5,
                    label=label,color=c,base=2)
    ax.axhline(1,color=gray,ls=":",lw=1)
    ax.set(title=title,xlabel="Train length",ylabel="Fraction of best squared fidelity",ylim=(-.03,1.05))
axes[0].legend(frameon=False,fontsize=9,loc="center left")
fig.savefig(ROOT/"lastpulse.png",dpi=180)
