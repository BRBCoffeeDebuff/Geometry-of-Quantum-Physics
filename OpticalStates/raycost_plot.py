"""43W. Concentration and the effect of balance."""
from math import pi
import matplotlib.pyplot as plt
from common import read,style,ink,blue,orange,gray,green,ROOT
style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(10.2,4.1))
rows = read("raycost-data")
def series(law,col):
    return [float(x[col]) for x in rows if x["law"]==law]
x = series("squeeze","v")
a.plot(x,series("squeeze","cost"),lw=2.5,c=blue,label="Phase cost")
a.plot(x,series("squeeze","balance"),lw=2.4,c=orange,label="Output bias")
a.set_xscale("log",base=2)
a.set_xticks([1,2,4,8,16,32,64,128],["1","2","4","8","16","32","64","128"])
a.set_xlabel("Stereographic squeeze factor")
a.set_xlim(1,128)
a.set_ylim(-.02,1.06)
a.legend(loc="center right",frameon=False,fontsize=10)
a.set_title("A bijection can collapse in cost",loc="left",fontweight="bold",pad=10)
x = [v/pi for v in series("twist","v")]
b.plot(x,series("twist","cost"),color=blue,lw=2.5,label="Phase cost")
b.plot(x,[2/3+8*h/15 for h in series("twist","tail")],color=green,ls="--",lw=2,label="Bound from higher harmonics")
b.axhline(2/3,color=gray,ls=":",lw=1.9,label="Isometry")
b.set_xlim(0,1)
b.set_ylim(.61,1.27)
b.set_title("A balanced twist costs more",loc="left",fontweight="bold",pad=10)
b.legend(loc="upper left",frameon=False,fontsize=9)
b.set_xlabel(r"Longitude twist strength  $\beta/\pi$")
for ax in (a,b):
    ax.grid(axis="y",alpha=.15)
fig.tight_layout(w_pad=2.7)
fig.savefig(ROOT/"raycost.png",dpi=180)
