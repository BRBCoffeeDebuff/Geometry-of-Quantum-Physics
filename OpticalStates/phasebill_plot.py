"""43P. Register discrimination and gauge choice."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,style,ink,blue,orange,gray,green,ROOT
style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(10,4.25))
d = read("phasebill-pulse")
for k,c,label in [("tv3",blue,"Three paths, optimal"),("pair",green,"Best two paths"),
                  ("tv4",orange,"Four equal paths"),("tv2",gray,"Two opposite paths")]:
    a.plot([float(x["strength"])/np.pi for x in d],[float(x[k]) for x in d],color=c,lw=2.5,label=label)
a.set_title("Which mirror made the pulse?",weight="bold",color=ink,loc="left",pad=10)
a.set_xlabel("Pulse strength divided by π")
a.set_xlim(0,1)
a.set_ylabel("Total variation distance")
a.legend(frameon=False,fontsize=10)
d = read("phasebill-median")
for name,c,label in [("sum",blue,"Sum"),("difference",orange,"Difference")]:
    rows = [x for x in d if x["orbit"]==name]
    b.plot([float(x["offset"]) for x in rows],[float(x["absolute"]) for x in rows],
           "o-",lw=2.2,color=c,ms=5,label=label)
b.axhline(float(d[0]["projector"]),ls=":",color=gray,lw=2,label="Projector cost, both")
b.set_title("Identical distances, different minima",weight="bold",color=ink,loc="left",pad=10)
b.set_xlabel("Integer reference shift")
b.set_ylabel("Mean absolute shift")
b.legend(frameon=False,fontsize=10)
for ax in (a,b):
    ax.grid(axis="y",alpha=.16)
fig.tight_layout(w_pad=2.5)
fig.savefig(ROOT/"phasebill.png",dpi=180)
