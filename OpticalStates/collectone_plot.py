"""48K. A sine pulse minimizes loss. A second very dark mode spoils the inverse."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,style,ROOT,blue,green,orange,ink

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.25),layout="constrained")
x=np.arange(10)
y=np.sin(np.pi*x/9)*np.sqrt(2/9)
a.plot(x,y,'o-',color=green,label='Best transmitted mode')
a.plot(x,y*(-1.)**(x+1),'o--',color=orange,label='Least transmitted mode')
a.axhline(0,lw=.6,color=ink)
a.set_xlabel("Time slot (zero outside 1 to 8)")
a.set_ylabel("Real amplitude")
a.set_title("A sign change can hide a second photon",weight='bold',pad=12)
a.legend(loc='lower left',fontsize=9,frameon=False)
a.set_ylim(-.8,.57)
s=read("collectone-data")
for key,c,label in [('maximum',green,'One in the best mode'),('pair',orange,'One in each of these modes'),
                     ('uniform',blue,'One in a flat wave')]:
    b.loglog([int(r["M"]) for r in s],[1-float(r[key]) for r in s],color=c,label=label,lw=2)
b.set(xlabel="Available time slots",ylabel="Probability of a count other than one")
b.set_title("Two inputs can nearly imitate one",weight="bold",pad=12)
b.legend(frameon=False,loc='lower left',fontsize=9)
fig.savefig(ROOT/"collectone.png",dpi=180)
