"""Guard measurements and the minimum energy required to cancel a whole window."""
import numpy as np
import matplotlib.pyplot as plt
from common import style,ROOT,read,blue,green,orange,gray
from tails import ground

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,5.4))
fig.subplots_adjust(top=.735,bottom=.22,left=.083,right=.97,wspace=.30)
a.bar(np.arange(5),.20,color=[orange,blue,blue,blue,orange],width=.88)
a.axhline(0,color=green,lw=4)
a.set(xticks=range(5),xticklabels=["Early","1","2","3","Late"],ylim=(0,.34),
      yticks=[0,.1,.2,.3],yticklabels=["0%","10%","20%","30%"],ylabel="Input energy per slot")
a.text(2,.235,"60% in the central window",ha="center",color=blue,weight="bold")
a.text(2,.292,"40% in the two outer slots",ha="center",color=orange,weight="bold")
a.text(2,.068,"All four differences vanish",color="white",size=9.9,ha="center",weight="bold",
       bbox=dict(fc=green,ec="none",pad=4.5))
a.set_title("Five equal waves, same phase",size=12,weight="bold",loc="left",pad=14)
for L,c in [(1,blue),(2,orange),(4,green)]:
    gs=np.r_[np.inf,np.logspace(5,-6,250),0]
    curve=np.array([ground(3,L,g)[1:3] for g in gs])
    b.plot(curve[:,0],curve[:,1],color=c,lw=2,label=f"{L} per side")
    pts=[r for r in read("tails-data") if float(r["W"])==3 and int(r["L"])==L and float(r["rho"])<=2*L/3]
    b.scatter([float(q["rho"]) for q in pts],[float(q["direct"]) for q in pts],color=c,s=15)
    b.scatter([2*L/3],[0],color=c,s=35)
b.set(xticks=[0,2/3,4/3,2,8/3],xticklabels=["0","2/3","4/3","2","8/3"],xlim=(-.05,2.76),
      ylabel="Least watched energy / central energy",xlabel="Allowed outer energy / central energy",
      ylim=(-.005,.16),yticks=[0,.05,.1,.15],yticklabels=["0%","5%","10%","15%"])
b.legend(title="Outer slots",loc="upper right",frameon=False,fontsize=10)
b.set_title("Longer monitoring makes hiding harder",size=12,weight="bold",loc="left",pad=14)
for ax in (a,b):
    ax.set_axisbelow(True)
    ax.grid(axis="y",alpha=.17)
fig.text(.04,.919,"How much extra light can erase the signal?",size=16.2,weight="bold")
fig.text(.04,.832,"The central window is three delays long. Each additional guard slot extends the observation by one delay on that side.",color=gray)
fig.text(.04,.041,"Left, the watched exit is dark during the gate. Right, the lines come from the proof and the dots from direct minimization.",color=gray,size=9.8)
fig.savefig(ROOT/"tails.png",dpi=180)
