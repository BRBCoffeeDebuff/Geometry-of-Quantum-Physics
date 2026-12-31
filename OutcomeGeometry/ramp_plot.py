"""The radial obstruction and the cost of a small calibration error."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,ROOT,style,ink,blue,orange,gray,green

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.65))
fig.subplots_adjust(left=.078,right=.98,bottom=.215,top=.80,wspace=.29)
fig.suptitle("Turning up a wave cannot guarantee a single unit",fontsize=16,fontweight="bold",y=.97)
data=read("ramp-curve")
x=np.array([float(d["r"]) for d in data])
for key,col,label in (("angle",gray,"Speed ceiling"),
                      ("positive",green,"Any signal"),("single",blue,"Exactly one unit")):
    a.plot(x,[float(d[key]) for d in data],color=col,ls="--" if key=="angle" else "-",lw=2,label=label)
a.axvline(1,c=gray,ls=":",lw=1)
a.scatter([1],[1/np.e],color=blue,zorder=4)
a.text(1.07,.23,"36.79%",fontsize=10,color=blue)
a.set(xlim=(0,2),ylim=(0,1.06),title="A fixed shape, increasing amplitude",xlabel="Amplitude in action coordinates",ylabel="Probability")
a.legend(fontsize=9,frameon=False,loc="upper left")
d=read("ramp-controls")
items=[d[i] for i in [0,1,4,5]]
x=np.arange(4)
for dx,k,c,label in ((-.17,"one",blue,"Exactly one"),(.17,"exponential",orange,"Average of $2^{-X}$")):
    b.bar(x+dx,[float(q[k]) for q in items],width=.34,color=c,label=label)
b.set_xticks(x,["Driven\nwave","Sure\nsingle","Matched\nmoments","Rescaled\nwave"])
b.set(ylim=(0,1.34),title="A close mean can hide a different law",ylabel="Probability or score")
b.legend(loc="upper center",fontsize=9,frameon=False,ncol=2)
fig.text(.5,.038,"A gain error of 0.01% removes the exact single-unit peak. The smooth energy score barely changes.",
         ha="center",color=gray,fontsize=10)
fig.savefig(ROOT/"ramp.png",dpi=180)
