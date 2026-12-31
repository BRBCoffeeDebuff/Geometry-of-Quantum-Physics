"""42I. Equal intensity and different boundary action."""
import numpy as np
import matplotlib.pyplot as plt
from common import style,read,ink,blue,orange,green,ROOT

style(plt)
fig,(ax,ay)=plt.subplots(1,2,figsize=(12,5))
fig.subplots_adjust(left=.08,right=.97,bottom=.18,top=.75,wspace=.29)
fig.text(.036,.91,"Mean power agrees at every instant, but the action changes",
         fontsize=17,color=ink,weight="bold")
for k,c,v in [(1,blue,3.),(4,orange,0.)]:
    x=np.linspace(0,1,2*k+1)
    z=np.r_[0.,np.repeat((-1.)**np.arange(2*k),2),0.]
    ax.plot(np.repeat(x,2),z+v,color=c,lw=2.1)
    ax.hlines(v,0,1,color=c,alpha=.25)
ax.set_yticks([-1,0,1,2,3,4],["−1","0","+1","−1","0","+1"])
ax.set_ylim(-1.43,4.45)
ax.set_xlim(-.025,1.025)
ax.set_xlabel("Time")
ax.set_ylabel("Signed field, two traces")
ax.set_title("Same power at every instant",pad=14)
r=read("localenergy-data")
x=[int(t["m"]) for t in r]
ay.loglog(x,[float(t["action"]) for t in r],color=blue,lw=2.25,marker="o",ms=5,label="Minimum action")
ay.loglog(x,[float(t["upper"]) for t in r],color=orange,ls="--",lw=1.85,label="Upper bound")
ay.set_xticks(x,[str(k) for k in x])
ay.set_ylim(.0015,.45)
ay.minorticks_off()
ay.legend(frameon=False,loc="lower left",fontsize=9.5)
ay.set_xlabel("Cycles in the same time")
ay.set_ylabel("Action in chosen units")
ay.set_title("A faster alternation costs less action",pad=14)
fig.savefig(ROOT/"localenergy.png",dpi=180)
