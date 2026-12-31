"""42F. Equal one-photon images and different probabilities for seeing two."""
import numpy as np
import matplotlib.pyplot as plt
from common import style,read,ink,orange,blue,green,ROOT
from inside import arrival

style(plt)
fig,(ax,ay)=plt.subplots(1,2,figsize=(12,4.95))
fig.subplots_adjust(left=.08,right=.97,bottom=.18,top=.75,wspace=.30)
fig.text(.035,.91,"One photon can escape while the average still looks concentrated",
         fontsize=16.2,color=ink,weight="bold")
t=np.linspace(-3,18,1601)
density=abs(arrival(t,4))**2
ax.axvspan(-1,1,color=green,alpha=.12,label="Time window")
for k,label,col in [(0,"Central wave",blue),(1,"Delayed wave",orange)]:
    ax.plot(t,density[:,k],color=col,label=label,lw=2)
ax.legend(frameon=False,fontsize=9)
ax.set_xlim(-3,18)
ax.set_ylim(0,max(density[:,0])*1.08)
ax.set_ylabel("Arrival density")
ax.set_xlabel("Time in clock units")
ax.set_title("Two waves, one inside the band at all delays",pad=14,fontsize=11.5)
r=read("inside-data")
for key,label,color,ls in [("mixed_same","Both in the same wave",green,"-"),
                            ("same","One in each wave",blue,"-"),
                            ("split","One in each, split receiver",orange,"--")]:
    ay.loglog([int(d["k"]) for d in r],[float(d[key]) for d in r],
              lw=2,marker="o",ms=4,ls=ls,color=color,label=label)
ay.set_ylim(1.e-9,.04)
ay.set_xticks([1,4,16,64,128],["1","4","16","64","128"])
ay.set_ylabel("Probability of storing the pair")
ay.set_xlabel("Delay in multiples of π clock units")
ay.set_title("Identical marginals, different pair records",pad=14,fontsize=11.5)
ay.legend(frameon=False,fontsize=9,loc="lower left")
fig.savefig(ROOT/"inside.png",dpi=180)
