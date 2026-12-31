"""44G. Wave displacement, detector allocation, and a singular fake return."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,style,blue,orange,gray,green,ROOT
style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(10.9,4.2))
rows = read("equalreturn-curve")
for name,c,lab in [("regular",blue,"Two independent units"),("cusp",orange,"Early zero"),
                    ("whole",green,"Whole pulse")]:
    z = [r for r in rows if r["law"]==name]
    p = np.array([float(r["p"]) for r in z])
    if name!="whole":
        a.plot(p,[float(r["mean"])/2 for r in z],color=c,lw=2.5,label=lab)
    b.plot(p,[float(r["back"]) for r in z],color=c,lw=2.4,label=lab)
for ax in (a,b):
    ax.set(xlabel="First wave fraction",xlim=(0,1),ylim=(-.04,1.07))
    ax.axvline(.2,color=gray,lw=.85,ls=":")
    ax.axvline(.8,color=gray,lw=.85,ls=":")
    ax.grid(alpha=.12)
    ax.legend(frameon=False,fontsize=9,loc="upper left" if ax==a else "upper center",
              bbox_to_anchor=None if ax==a else (.5,.91))
a.set_title("The alternative turns sharply",fontsize=12,loc="left",weight="bold")
b.set_title("A half-cycle delay followed by reversal",fontsize=12,loc="left",weight="bold")
a.set_ylabel("Mean share in first arm")
b.set_ylabel("Full return probability")
b.scatter([.2,.2],[0,.1296],color=[orange,blue],s=32,zorder=4)
fig.tight_layout(w_pad=2.4)
fig.savefig(ROOT/"equalreturn.png",dpi=180)
