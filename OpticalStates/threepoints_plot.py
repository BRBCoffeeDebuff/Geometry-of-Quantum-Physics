"""43Y. Binary calibration, scalar three-point mimic and a fourth direction."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,ink,blue,orange,gray,green,ROOT
from threepoints import K
style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(10.3,4.15))
rows = read("threepoints-data")
x = [float(s["degrees"]) for s in rows]
for name,label,c,ls in [("cube","Three-copy parity",gray,"--"),("linear","One qubit",blue,"-"),
                        ("plateau","Passes every triple",orange,"-")]:
    a.plot(x,[float(r[name]) for r in rows],c=c,label=label,lw=2.2,ls=ls)
a.axvline(120,c=gray,lw=1.2,ls=":")
a.scatter([120],[.25],c=blue,edgecolor="white",s=55,zorder=4)
a.set_title("Two laws agree at 120°",loc="left",pad=10,fontweight="bold")
a.set_xlabel("Separation on the sphere (degrees)")
a.set_ylabel("Match probability")
a.set_xticks(np.arange(0,181,30))
a.set_xlim(0,180)
a.set_ylim(-.035,1.08)
a.legend(fontsize=9,frameon=False,loc="upper right")
t = np.linspace(0,90,361)
z = np.cos(t*np.pi/180)
for name,c,label in [("linear",blue,"One qubit"),("plateau",orange,"Passes every triple")]:
    b.plot(t,(K(z,name)+2*K(-z/2,name))**2,lw=2.5,c=c,label=label)
b.set_ylim(-.009,.16)
b.set_xlim(0,90)
b.set_xticks([0,15,30,45,60,75,90])
b.set_title("The fourth setting exposes it",loc="left",pad=10,fontweight="bold")
b.set_ylabel("Squared sum of three contrasts")
b.set_xlabel("Fourth direction above the trine (degrees)")
b.legend(fontsize=9,frameon=False,loc="upper right")
b.scatter([30],[(.5-np.sqrt(3)/2)**2],color=orange,zorder=4)
for ax in (a,b):
    ax.grid(axis="y",alpha=.14)
fig.tight_layout(w_pad=2.6)
fig.savefig(ROOT/"threepoints.png",dpi=180)
