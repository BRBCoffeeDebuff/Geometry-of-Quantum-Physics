"""44C. Invisible distortion at one angle and visible singular motion in an average."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,ink,blue,orange,green,gray,ROOT
style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(10.4,4.2))
d = read("arcmean-hidden")
x = [np.degrees(float(r["h"])) for r in d]
for name,label,c,ls in [("actual","Hidden distortion",orange,"-"),("ref","Qubit",blue,"--")]:
    a.plot(x,[100*float(r[name]) for r in d],lw=2.3,c=c,ls=ls,label=label)
a.set_xlim(0,21)
a.set_ylim(-.13,3.6)
a.axvline(15,ls=":",c=gray)
a.set_xlabel("Turn on sphere (degrees)")
a.set_ylabel("Mean miss rate (%)")
a.set_title("Agreement can stop at 15°",loc="left",fontweight="bold",pad=10)
a.legend(loc="upper left",frameon=False,fontsize=9)
d = read("arcmean-staircase")
for k,label,c in [(15,"Depth 15",orange),(4,"Depth 4",green),(2,"Depth 2",gray)]:
    r = [v for v in d if int(v["depth"])==k]
    b.errorbar([int(t["n"]) for t in r],[float(t["ratio"]) for t in r],
               yerr=[2*float(t["se"]) for t in r],lw=2,fmt="o-",ms=4,c=c,capsize=2,label=label)
h = np.pi/np.array([int(t["n"]) for t in r])
b.plot(np.pi/h,4*np.sin(h/2)**2/h**2,color=blue,ls="--",label="Qubit")
b.set_xscale("log",base=3)
b.set_xticks(3**np.arange(1,8),3**np.arange(1,8))
b.set_xlabel("Steps per half circle")
b.set_ylabel(r"Scaled miss rate  $4\,\overline{q}/h^2$")
b.set_title("Small turns expose hidden motion",loc="left",fontweight="bold",pad=10)
b.legend(loc="upper left",fontsize=9,frameon=False)
for ax in (a,b):
    ax.grid(axis="y",alpha=.13)
fig.tight_layout(w_pad=2.3)
fig.savefig(ROOT/"arcmean.png",dpi=180)
