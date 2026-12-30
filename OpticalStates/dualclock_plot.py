import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,style,blue,orange,green,gray,ROOT
import numpy as np

style(plt)
fig,axes=plt.subplots(1,2,figsize=(11.5,4.25),layout="constrained")
r=read("dualclock-data")
x=np.array([.238,.327])
y=(3*float(r[0]["frequency"])-x)/2
ax=axes[0]
ax.fill_between(x,.23,y,color=gray,alpha=.11)
ax.plot(x,y,":",color=gray,label="Four-level ceiling at fixed spectrum")
for i,txt,delta,color in [(1,"Stationary",(6,-10),gray),(2,"Two",(7,0),gray),(3,"Three",(-8,-12),orange),(4,"Five and pure",(-88,-15),blue)]:
    xx,yy=float(r[i]["first"]),float(r[i]["second"])
    ax.plot(xx,yy,"o",color=color)
    ax.annotate(txt,(xx,yy),xytext=delta,textcoords="offset points",fontsize=9,color=color)
ax.set(xlim=(.238,.327),ylim=(.232,.321),xlabel="First gate",ylabel="Second gate",title="Two gates exclude every four-level drive")
ax.legend(frameon=False,fontsize=9,loc="upper right")
ax=axes[1]
j=np.arange(3)
for k,c,label,shift in [(0,green,"Pure wave",-.10),(4,blue,"Five levels",.10),(3,orange,"Three levels",0)]:
    v=[float(r[k][key]) for key in ["first","second","third"]]
    ax.scatter(j+shift,v,color=c,s=52,label=label)
ax.set_xticks(j,["First","Second","Third"])
ax.set(ylim=(.215,.34),ylabel="Fraction of initial light",xlabel="Time gate",title="A third reading separates the examples")
ax.legend(frameon=False,fontsize=9,loc="upper right")
fig.savefig(ROOT/"dualclock.png",dpi=180)
