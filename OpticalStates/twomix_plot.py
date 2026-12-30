"""43S. An all-degree guarantee and a four-setting failure."""
import matplotlib.pyplot as plt
from common import read,style,ink,blue,orange,gray,green,ROOT
style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(10,4))
d = read("twomix-data")[:23]
a.plot([int(x["q"]) for x in d],[float(x["min_loss"]) for x in d],"o-",ms=4,color=blue)
a.axhline(.25,color=orange,ls="--",lw=1.6)
a.text(6,.205,"Guaranteed fraction ¼",color=orange)
a.set_xlabel("Harmonic index q   (linear at zero)")
a.set_ylabel("Least fraction detected")
a.set_title("Two bases with full resolution",loc="left",weight="bold",color=ink,pad=10)
a.set_ylim(-.02,.5)
d = [x for x in read("twomix-alias") if x["model"]=="alias" and int(x["d"])<=12]
b.bar(range(len(d)),[100*float(x["average"]) for x in d],color=green,width=.68)
b.set_xticks(range(len(d)),[x["d"] for x in d])
b.set_title("A nonlinear device hidden at four",loc="left",weight="bold",color=ink,pad=10)
b.set_xlabel("Equally spaced settings per angle")
b.set_ylabel("Outside the two labels (%)")
b.annotate("Missed entirely",xy=(2,.01),xytext=(.05,.93),color=orange,
           arrowprops={"arrowstyle":"->","color":orange})
for ax in (a,b):
    ax.grid(axis="y",alpha=.15)
    ax.set_axisbelow(True)
fig.tight_layout(w_pad=2.6)
fig.savefig(ROOT/"twomix.png",dpi=180)
