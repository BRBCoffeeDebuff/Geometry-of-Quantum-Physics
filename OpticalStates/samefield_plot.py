"""42X. A quiet gate and its delayed response."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,ink,blue,orange,gray,green
from samefield import response,Q

style(plt)
fig,(ax,ay)=plt.subplots(1,2,figsize=(11.8,4.85))
fig.subplots_adjust(left=.073,right=.976,bottom=.17,top=.76,wspace=.28)
fig.text(.046,.91,"Identical blank readings can hide a delayed response",fontsize=17,color=ink,weight="bold")
x=np.linspace(0,2,501)
ax.plot(x,1+.8*np.cos(Q*np.log(2)*x),color=orange,lw=2.5,label="Modulated field")
ax.axhline(1,ls="--",color=blue,lw=2,label="Smooth current")
ax.set_xlim(0,2)
ax.set_ylim(0,2.35)
ax.set_xticks([0,.5,1,1.5,2],["1",r"$\sqrt{2}$","2",r"$2\sqrt{2}$","4"])
ax.set_xlabel("Relative angular frequency")
ax.set_ylabel("Weight relative to the smooth current")
ax.legend(loc="upper center",fontsize=9.2,frameon=False,ncol=2,columnspacing=.95)
ax.set_title("Real-time spectrum, same tent variance",fontsize=11.5,pad=13)
x=np.linspace(2.02,9,801)
ay.plot(x,np.exp(-.5)*np.sin(response(x,.8)),color=orange,lw=2.4)
ay.axhline(0,ls="--",color=blue,lw=2)
r=[d for d in read("samefield-data") if d["cutoff"]=="4096" and d["ripple"]=="0.8" and float(d["delay"])<9]
ay.scatter([float(d["delay"]) for d in r],[float(d["score"]) for d in r],s=20,color=ink,zorder=4)
ay.set_xlim(2,9)
ay.set_ylim(-.33,.33)
ay.set_xlabel("Delay in gate half-widths")
ay.set_ylabel("Mean signed sine score")
ay.set_title("Response after the drive has ended",fontsize=11.5,pad=13)
ay.annotate("Test at 3",xy=(3,-.07692),xytext=(2.48,.12),arrowprops=dict(arrowstyle="->",color=gray),fontsize=10)
fig.savefig(ROOT/"samefield.png",dpi=180)
