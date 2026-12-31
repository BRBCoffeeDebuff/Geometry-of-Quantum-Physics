"""44B. Local controls versus a global response."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,ink,blue,orange,green,gray,ROOT
style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(10.5,4.2))
r = read("localangle-data")
x = [np.degrees(float(t["h"])) for t in r]
for name,c,label in [("linear",blue,"Qubit"),("plateau",orange,"Triples alone"),
                     ("perturbed",green,"Local cap alone")]:
    a.plot(x,[float(t[name]) for t in r],color=c,lw=2.3,label=label)
a.set_xlabel("Separation on sphere (degrees)")
a.set_xlim(0,180)
a.set_xticks(np.arange(0,181,30))
a.set_ylabel("Match probability")
a.set_ylim(-.035,1.06)
a.legend(loc="upper right",fontsize=9,frameon=False)
a.set_title("Each condition alone can fail",loc="left",pad=10,fontweight="bold")
r = read("localangle-chain")
for s,e,c,lab in [(1,0,blue,"Exact cap"),(1.01,0,orange,"1% speed excess"),(1,.02,green,"0.02 rad endpoint loss")]:
    d = [v for v in r if abs(float(v["theta"])-np.arccos(.4))<1e-9 and float(v["L"])==s and float(v["slack"])==e]
    b.loglog([int(v["n"]) for v in d],[float(v["pmax"])-float(v["pmin"]) for v in d],"o-",c=c,lw=2,ms=4,label=lab)
b.set_xlabel("Steps on each side of the target")
b.set_ylabel("Width of allowed probability interval")
b.legend(loc="lower left",fontsize=9,frameon=False)
b.set_title("Chaining around the 70% setting",loc="left",pad=10,fontweight="bold")
b.set_xticks([2,4,8,16,32,64,128],[2,4,8,16,32,64,128])
for ax in (a,b):
    ax.grid(axis="y",alpha=.17)
fig.tight_layout(w_pad=2.6)
fig.savefig(ROOT/"localangle.png",dpi=180)
