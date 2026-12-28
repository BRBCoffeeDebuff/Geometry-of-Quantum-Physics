"""29A. One area law and three measured distributions."""
from matplotlib import pyplot as plt
import numpy as np
from loop import M,V,W,kick,loop
from common import ROOT,style,ink,blue,orange,green,gray
style(plt)
fig=plt.figure(figsize=(12.8,6.3))
fig.text(.06,.904,"Same phase. Same average energy. Different individual readings.",fontsize=18.3,weight="bold")
fig.text(.06,.822,"Close a loop to measure phase. On fresh runs make one push and measure the energy it leaves behind.",fontsize=12,color=gray)
gs=fig.add_gridspec(1,2,left=.077,right=.97,bottom=.24,top=.665,width_ratios=[.88,1.3],wspace=.36)
a,b=[fig.add_subplot(gs[k]) for k in range(2)]
a.set_title("Four pushes return the wave",loc="left",weight="bold",fontsize=13,pad=16)
b.set_title("Three models for the same open push",loc="left",weight="bold",fontsize=13,pad=16)
xy=np.vstack(([0.,0.],np.cumsum(loop(M),axis=0)))
a.fill(*xy.T,facecolor="#dcf0ee",edgecolor=green,linewidth=2)
for i,(p,q) in enumerate(zip(xy,xy[1:])):
    a.annotate("",p+.62*(q-p),p+.4*(q-p),arrowprops=dict(arrowstyle="-|>",color=green,lw=2,mutation_scale=16))
a.text(.85,.38,"0.90 rad",color=green,fontsize=15,weight="bold",ha="center",va="center")
a.scatter([0],[0],color=ink,s=45,zorder=5)
a.set_xlim(-.1,1.83)
a.set_aspect("equal",adjustable="datalim")
a.set_yticks([0,.25,.5,.75,1])
a.set_xlabel("First wave component")
a.set_ylabel("Second wave component")
v=kick(np.sqrt(2)*np.array([.6,.8]),72)
p=abs(v)**2
q=np.zeros(len(v))
q[0]=.5
q[::2]+=.5*p[:len(v)//2]
x=np.arange(7)
b.bar(x-.18,p[:7],.19,color=blue,label="Oscillator")
b.bar(x,np.eye(1,7,1)[0],.17,color=green,label="Continuous work")
b.bar(x+.18,q[:7],.19,color=orange,label="Hidden doubling")
b.set_ylim(0,1.04)
b.set_xlim(-.48,6.52)
b.set_xticks(x)
b.set_xlabel("Energy in units of the predicted step")
b.set_ylabel("Fraction of trials")
b.legend(frameon=False,loc="upper right")
fig.text(.06,.062,"The reference phase is measured against a bypass. The bars show the first seven readings. All three complete distributions have mean one.",color=gray,fontsize=10.85)
fig.savefig(ROOT/"loop.png",dpi=160,facecolor="white")
