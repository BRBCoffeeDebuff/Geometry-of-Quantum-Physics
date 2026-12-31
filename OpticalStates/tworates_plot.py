"""41Z. The same two receiver traces can coexist with different spectra."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,ink,blue,green,orange,ROOT

style(plt)
fig,(ax,ay)=plt.subplots(1,2,figsize=(12,4.8))
fig.subplots_adjust(left=.075,right=.97,bottom=.19,top=.74,wspace=.28)
fig.text(.025,.91,"A pure pulse and a mixture that fool two scans",color=ink,weight="bold",size=17)
q=read("tworates-spectra")
x=[float(z["x"]) for z in q]
ax.plot(x,[float(z["pure"]) for z in q],color=blue,lw=2.5,label="Pure")
ax.plot(x,[float(z["mixed"]) for z in q],color=orange,lw=2.1,ls="--",label="Mixture")
ax.set_title("Their frequency distributions differ",pad=14)
ax.set_xlabel("Frequency in units of the lower decay rate")
ax.set_ylabel("Probability density")
ax.legend(frameon=False,ncol=2,loc="upper left")
ax.set_xlim(min(x),max(x))
ax.set_xticks([1.94,1.97,2.,2.03,2.06])
ax.set_ylim(0,ax.get_ylim()[1]*1.18)
r=read("tworates-scan")
for b,c in [(1.,green),(1.5,ink)]:
    t=[z for z in r if float(z["b"])==b]
    p=[float(z["a"]) for z in t]
    ay.plot(p,[float(z["pure"])*1.e12 for z in t],color=c,lw=3,label="Rate "+str(b))
    ay.plot(p,[float(z["mixed"])*1.e12 for z in t],color="white",lw=1,ls=(0,(4,4)))
ay.set_title("Both sources give the same curves",pad=14)
ay.set_xlim(.01,5)
ay.set_xlabel("Pitch in units of the lower decay rate")
ay.set_ylabel("Stored fraction × 10¹²")
ay.legend(frameon=False)
fig.savefig(ROOT/"tworates.png",dpi=180)
