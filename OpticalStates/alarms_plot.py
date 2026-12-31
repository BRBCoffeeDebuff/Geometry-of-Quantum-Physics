"""39Y. Compare the geometrical limit and three operations."""
import numpy as np
import matplotlib.pyplot as plt
from common import style,ROOT,read,gray,orange,blue,green
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.15,5.48))
fig.subplots_adjust(top=.735,bottom=.241,left=.087,right=.966,wspace=.32)
fig.text(.034,.91,"How much does a signal tell us?",fontsize=19,weight="bold")
fig.text(.034,.835,"The two panels compare signal rates on equal numbers of blank and photon trials. A smaller ratio makes the signal more informative.",color=gray)
z=read("alarms-angle")
r=np.array([float(row["r"]) for row in z])
v=np.array([float(row["minimum"]) for row in z])
a.plot(r,v,color=blue,lw=2.3)
a.axhline(1,color=gray,lw=1,ls="--")
a.fill_between(r,1,v,where=v>1,color=orange,alpha=.13)
a.set(xlim=(.1,1),yscale="log",ylim=(.008,10),xticks=[.1,.25,.5,.75,1.],
      ylabel="Minimum limiting ratio",xlabel="Normalized oriented area   r")
a.text(.47,1.32,"Equal signal rates",color=gray)
a.text(.185,3.8,"Blanks favored",color=orange,weight="bold")
c=read("alarms-threshold")[0]
a.scatter(float(c["r"]),float(c["minimum"]),s=50,color=green,zorder=4)
a.text(.37,.048,"Cubic pair    0.07072",color=green,weight="bold")
a.scatter(1/np.sqrt(7),1,s=27,color=orange,zorder=4)
a.set_title("As removal approaches perfection",weight="bold",pad=11,fontsize=12)
for key,name,color in [("old","Initial inverse",orange),("weighted","Blank-weighted inverse",green)]:
    z=[row for row in read("alarms-curve") if row["label"]==key]
    b.plot([int(row["n"]) for row in z],[float(row["ratio"]) for row in z],'.-',ms=6,lw=2,color=color)
b.axhline(1,color=gray,ls="--",lw=1)
b.text(2.4,.57,"Equal signal rates",color=gray)
b.text(34,5.3,"Initial inverse",color=orange,weight="bold")
b.text(4.6,.104,"Blank-weighted inverse",color=green,weight="bold")
b.set(xscale="log",yscale="log",xticks=[2,8,32,128,512],xticklabels=["2","8","32","128","512"],
      ylim=(.045,16),xlabel="Number of levels handled",ylabel="Blank rate / photon rate")
b.set_title("Same cubic pair, different operations",weight="bold",pad=11,fontsize=12)
for ax in [a,b]:
    ticks=[.01,.1,1] if ax==a else [.1,1,10]
    ax.set_yticks(ticks,labels=[str(v) for v in ticks])
fig.text(.034,.053,"Both filters approach the best leading signal rate on photon inputs. Only the second also approaches the smallest possible blank ratio.",color=gray,fontsize=9.5)
fig.savefig(ROOT/"alarms.png",dpi=180)
