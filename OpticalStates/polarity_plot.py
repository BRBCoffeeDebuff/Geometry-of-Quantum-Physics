"""42L. Compare shot counts for a fixed target error."""
import matplotlib.pyplot as plt
from common import read,ROOT,style,ink,blue,green,orange

style(plt)
fig,(ax,ay)=plt.subplots(1,2,figsize=(12,4.85))
fig.subplots_adjust(left=.082,right=.98,bottom=.18,top=.75,wspace=.29)
fig.text(.04,.91,"Can two receivers agree on which way is up?",fontsize=17,color=ink,weight="bold")


def lines(ax,slug,keys):
    rows=read("polarity-"+slug)
    x=[int(row["D"]) for row in rows]
    for col,colour,name in keys:
        ax.loglog(x,[float(row[col]) for row in rows],marker="o",lw=2,ms=5,
                  color=colour,label=name)
    ax.set_xticks(x,[str(j) for j in x])
    ax.minorticks_off()
    ax.grid(visible=True,axis="y",color="#dae2ea",lw=.7)
    ax.legend(loc="upper left",frameon=False,fontsize=9)
    ax.set_xlabel("Separation in window half-widths")


lines(ax,"data",[("bit_pairs",blue,"Two signs"),("analogue",orange,"Two amplitudes"),
                 ("necessary_est",green,"Quantum lower bound")])
ax.set_title("Two fixed windows, 1% error target",fontsize=12,pad=13)
ax.set_ylabel("Independent preparations")
lines(ay,"chain",[("direct_pairs",blue,"Endpoint preparations"),
                  ("simultaneous_bits",orange,"All bits in the array"),
                  ("simultaneous_shots",green,"Preparations for array")])
ay.set_title("Add receivers every four units",fontsize=12,pad=13)
ay.set_ylabel("Count for sign measurements")
fig.savefig(ROOT/"polarity.png",dpi=180)
