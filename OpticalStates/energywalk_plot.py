import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,style,blue,orange,green,gray,ROOT

style(plt)
fig,axes=plt.subplots(1,2,figsize=(11.8,4.15),layout="constrained")
r=read("energywalk-data")
for ax,J in zip(axes,(4,16)):
    a=[t for t in r if int(t["J"])==J]
    for key,label,c in [("end_only","Final energy only",gray),("exit","All tone readings",blue),
                        ("optimal_trace","Best joint test",orange)]:
        ax.semilogx([int(t["m"]) for t in a],[float(t[key]) for t in a],"o-",color=c,ms=4,base=2,label=label)
    ax.set(title=f"Drive starts {J} steps from each end",xlabel="Number of pulses",ylabel="Smallest distinguishability",ylim=(-.03,1.05))
    ax.legend(frameon=False,fontsize=9,loc="upper left")
fig.savefig(ROOT/"energywalk.png",dpi=180)
