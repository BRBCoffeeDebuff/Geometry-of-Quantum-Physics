import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
from common import read,ROOT,style,blue,gray,orange,green

style(plt)
fig,(ax,bx)=plt.subplots(1,2,figsize=(10.8,4),layout="constrained")
rows=read("several-cost")
m=np.array([int(x["m"]) for x in rows])
for k,c,label in [("one",blue,"Any accepted mode"),("one_mode",orange,"One specified mode")]:
    y=np.array([float(x[k]) for x in rows])
    ax.plot(m,y,lw=2.2,color=c,label=label)
    direct=[x for x in read("several-data") if x["mixing"]=="equal" and x["reverse"]=="0"]
    ax.scatter([int(t["m"]) for t in direct],[float(t["one" if k=="one" else "largest"]) for t in direct],color=c,s=23)
ax.set(xscale="log",xlim=(1.8,109),ylim=(0,1.04),xlabel="Mixed channels in one group",title="Chance of one quantum")
ax.set_xticks([2,3,5,10,20,50,100],labels=[2,3,5,10,20,50,100])
ax.yaxis.set_major_formatter(PercentFormatter(1))
ax.legend(frameon=False,loc="center right")
for k,c,label in [("cost",green,"Many balancing channels"),("compact_energy",gray,"One balancing channel")]:
    bx.plot(m,[float(x[k]) for x in rows],color=c,lw=2.2,label=label)
bx.set(xscale="log",yscale="log",xlim=(1.8,109),ylim=(.8,1.2e4),xlabel="Mixed channels in one group",ylabel=r"Energy in units of $\hbar\Omega$",title="Cost on the periodic ladder")
bx.set_xticks([2,3,5,10,20,50,100],labels=[2,3,5,10,20,50,100])
bx.legend(frameon=False,loc="upper left")
fig.savefig(ROOT/"several.png",dpi=180)
