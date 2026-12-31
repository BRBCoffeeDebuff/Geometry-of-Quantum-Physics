"""43Z. Three trines at specified heights and their calibration demands."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,style,ink,blue,orange,gray,green,ROOT
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(10.1,4.0))
for i,h in enumerate(read("seventyrate-shapes")):
    x = np.array([float(h[k]) for k in ("x","y","z")])
    for v in set(x):
        count = sum(x==v)
        color = {-.5:orange,.4:blue}.get(v,green)
        y = 3-i
        a.plot([v,v],[y-.33,y+.33],color=color,alpha=.13,lw=2)
        a.scatter([v]*count,y+np.linspace(-.11,.11,count) if count==2 else [y],
                  s=70,color=color,zorder=4)
a.set_xticks([-.5,-.2,.1,.4],["−0.5","−0.2","0.1","0.4"])
a.set_yticks([1,2,3],["Shape 3","Shape 2","Shape 1"])
a.set_xlim(-.61,.51)
a.set_ylim(.4,3.8)
a.text(-.5,3.53,"Edge",ha="center",color=orange,fontsize=10)
a.text(.4,3.53,"Target",ha="center",color=blue,fontsize=10)
a.set_xlabel("Dot products with the fourth direction")
a.set_title("Three heights sum to zero",loc="left",pad=10,fontweight="bold")
a.grid(axis="x",alpha=.17)
rows = [q for q in read("seventyrate-data") if q["subset"]=="123" and 0<float(q["delta"])<=.001]
x = [float(q["delta"]) for q in rows]
l,h = [[100*float(q[k]) for q in rows] for k in ["low","high"]]
b.fill_between(x,l,h,color=blue,alpha=.14)
for vals in [l,h]:
    b.plot(x,vals,"o-",color=blue,ms=4)
b.axhline(70,color=gray,ls="--")
b.axvline(1e-5,color=orange,ls=":")
b.set_xscale("log")
b.set_xlabel("Excess above 0.25 at 120°")
b.set_ylabel("Allowed match rate (%)")
b.set_title("Precision at the 70% target",loc="left",pad=10,fontweight="bold")
b.grid(axis="y",alpha=.14)
fig.tight_layout(w_pad=2.5)
fig.savefig(ROOT/"seventyrate.png",dpi=180)
