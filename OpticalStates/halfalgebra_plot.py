"""43A. Disjoint filters referenced to the same cut."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,ink,blue,orange,gray,green

style(plt)
fig,(ax,ay)=plt.subplots(1,2,figsize=(11.6,4.9))
fig.subplots_adjust(left=.073,right=.97,bottom=.18,top=.77,wspace=.31)
fig.text(.04,.91,"Two disjoint readings of one blank can have opposite signs",fontsize=16.6,color=ink,weight="bold")
x=np.geomspace(1e-5,8,2000)
for sign,col,label in [(-1,blue,"Left"),(1,orange,"Right")]:
    ax.fill_between(sign*x,0,np.exp(-.5*np.log(x)**2),color=col,alpha=.13)
    ax.plot(sign*x,np.exp(-.5*np.log(x)**2),lw=2.3,color=col,label=label)
ax.axvline(0,color=gray,ls=":",lw=1.5)
ax.set_xlabel("Time from the cut in reference units")
ax.set_ylabel("Receiver weight")
ax.set_title("Each receiver uses one side",pad=12,fontsize=11.5)
ax.set_xlim(-7,7)
ax.set_ylim(0,1.12)
ax.legend(frameon=False,loc="upper right",fontsize=9)
for width,col in [("0.5",green),("1",blue),("2",orange)]:
    rows=[r for r in read("halfalgebra-score") if r["s"]==width]
    e=np.linspace(0,1,120)
    k=float(rows[-1]["rho"])
    ay.plot(e,.5+np.arcsin(k*e)/np.pi,color=col,lw=2.4,label="Log width "+width)
ay.axhline(.5,color=gray,ls="--",label="Independent")
ay.scatter([.8],[float([r for r in read("halfalgebra-score") if r["s"]=="1" and r["eta"]=="0.8"][0]["same"])],
           color=blue,edgecolor="white",s=75,zorder=4)
ay.set_xlabel("Power transmission")
ay.set_ylabel("Probability of equal signs")
ay.set_xlim(0,1)
ay.set_ylim(.25,.525)
ay.set_title("Wider weights reveal more correlation",pad=12,fontsize=11.5)
ay.legend(frameon=False,loc="lower left",fontsize=9)
fig.savefig(ROOT/"halfalgebra.png",dpi=180)
