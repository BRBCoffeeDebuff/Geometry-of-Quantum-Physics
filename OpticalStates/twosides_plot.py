"""43X. Traces of the rigid solution and short-range contribution."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,ink,blue,orange,gray,green,ROOT
style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(10.2,4.1))
a.plot([0,1],[0,2/3],color=blue,lw=2.6,label="Inside")
r = np.linspace(1,3,200)
a.plot(r,-r**-2/3,color=orange,lw=2.6,label="Outside")
a.axhline(0,color=gray,alpha=.45,lw=1)
a.plot([1,1],[-1/3,2/3],ls=":",color=gray)
a.scatter([1,1],[-1/3,2/3],color=[orange,blue],zorder=4)
a.text(1.09,.25,"Unit jump",fontsize=10)
a.set_ylim(-.4,.8)
a.set_xlim(0,3)
a.set_ylabel("Field per unit boundary mode")
a.legend(loc="upper right",frameon=False,fontsize=10)
a.set_xlabel("Auxiliary radius")
a.set_title("Two fields share the cost",loc="left",fontweight="bold",pad=10)
rows = read("twosides-data")
for i,c,name in [(0,blue,"Rigid"),(7,orange,"Twisted"),(14,green,"Squeezed")]:
    data = rows[i:i+7]
    x = [0]+[float(z["lo"]) for z in data[::-1]]
    y = [float(data[0]["full"])]+[float(z["long"]) for z in data[::-1]]
    b.plot(x,y,".-",color=c,lw=2,label=name,ms=7)
b.set_xlim(-.025,1.03)
b.set_ylim(.18,1.3)
b.legend(loc="upper right",frameon=False,fontsize=9)
b.set_title("Short chords matter",loc="left",fontweight="bold",pad=10)
b.set_xlabel("Smallest included chord")
b.set_ylabel("Cost retained")
for ax in (a,b):
    ax.grid(axis="y",alpha=.14)
fig.tight_layout(w_pad=2.7)
fig.savefig(ROOT/"twosides.png",dpi=180)
