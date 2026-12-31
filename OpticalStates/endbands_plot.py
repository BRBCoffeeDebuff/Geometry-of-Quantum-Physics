"""44Q. Same calibration, different answers and information requirements."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,style,blue,orange,green,gray,ROOT

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.1,4.5))
rows=read("endbands-data")
for k,title,color in [("0","Uniform hemisphere",gray),("2","Qubit",blue),("12","15° calibration",orange)]:
    r=[x for x in rows if x["k"]==k and int(x["deg"])<=90]
    a.plot([int(x["deg"]) for x in r],[1-float(x["miss"]) for x in r],label=title,color=color,lw=2.3)
a.axvspan(0,15,color=green,alpha=.1)
a.plot([60,60],[.70407845,.75],color=green,lw=2,marker="o",ms=4)
a.annotate("4.59 points",(60,.73),xytext=(64,.86),ha="center",fontsize=10,color=green,
           arrowprops=dict(arrowstyle="->",color=green))
a.set(xlabel="Separation on the sphere (degrees)",ylabel="Yes probability",xlim=(0,90),xticks=range(0,91,15),ylim=(.49,1.02))
a.set_title("Agree nearby, differ at 60°",loc="left",fontsize=12,weight="bold")
a.legend(frameon=False,fontsize=9,loc="lower left")
cost=read("endbands-cost")
d=[float(x["deg"]) for x in cost]
b.plot(d,[float(x["info"]) for x in cost],color=orange,label="Best radial hemisphere",marker="o",ms=4)
b.plot(d,[float(x["floor"]) for x in cost],color=green,label="Chain bound, any record",marker="o",ms=4)
b.axhline(float(cost[-1]["info"]),color=blue,ls="--",lw=1.6,label="Full qubit law")
b.set(xticks=range(0,91,15),xlim=(-1,91),ylim=(.98,1.31),xlabel="Calibrated radius at each end (degrees)",ylabel="Classical information (bits)")
b.legend(frameon=False,fontsize=9,loc="center right")
b.set_title("Local calibration costs less",loc="left",fontsize=12,weight="bold")
for ax in (a,b):
    ax.grid(alpha=.15)
fig.tight_layout(pad=1.4,w_pad=2.4)
fig.savefig(ROOT/"endbands.png",dpi=180)
