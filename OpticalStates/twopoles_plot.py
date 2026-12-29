"""42E. Splitting before storage and the cost of alternating phases."""
import numpy as np
import matplotlib.pyplot as plt
from common import style,read,ink,orange,blue,green,ROOT

style(plt)
fig,(ax,ay)=plt.subplots(1,2,figsize=(12,5.0))
fig.subplots_adjust(left=.09,right=.97,bottom=.18,top=.75,wspace=.31)
fig.text(.04,.91,"Tuning two chambers independently helps with broad pulses",
         fontsize=16.5,color=ink,weight="bold")
rows=read("twopoles-width")
for name,factor,c,label in [("broad",.5,green,"No filtering"),("two",1,blue,"Split first"),
                             ("one",.5,orange,"Store first")]:
    ax.loglog([float(r["L"]) for r in rows],[factor*float(r[name]) for r in rows],
              color=c,lw=2.4,label=label)
ax.set_ylim(1.e-10,1)
ax.legend(loc="lower left",fontsize=9,frameon=False)
ax.set_ylabel("Lower bound per incident pair")
ax.set_xlabel("Duration × angular bandwidth")
ax.set_title("One photon at each output",pad=14)
rows=[r for r in read("twopoles-signs") if r["grid"]=="2"]
for name,field,c,label in [("same","narrow",green,"Aligned, narrow resonance"),
                             ("signed","best",blue,"Coded, best in scan"),
                             ("signed","narrow",orange,"Coded, narrow resonance")]:
    r=[v for v in rows if v["case"]==name]
    ay.loglog([int(v["n"]) for v in r],[float(v[field]) for v in r],
              color=c,lw=2,marker='o',ms=4,label=label)
ay.set_xticks([4,8,16,32,64,128],["4","8","16","32","64","128"])
ay.minorticks_off()
ay.legend(loc="lower left",fontsize=9,frameon=False)
ay.set_ylim(5.e-6,1.3)
ay.set_xlabel("Number of pulses in the train")
ay.set_ylabel("Fraction stored in one chamber")
ay.set_title("Changing the signs of a pulse train",pad=14)
fig.savefig(ROOT/"twopoles.png",dpi=180)
