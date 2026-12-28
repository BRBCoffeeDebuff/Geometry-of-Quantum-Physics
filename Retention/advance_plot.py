"""A relative time test on the paid part instead of the whole."""
import numpy as np
import matplotlib.pyplot as plt
from advance import logan
from common import ROOT,read,style,ink,orange,blue,green,gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,5.25))
fig.subplots_adjust(top=.73,bottom=.21,left=.075,right=.97,wspace=.33)
u=np.linspace(0,5,1001)
a.axvspan(0,1,color=gray,alpha=.085)
a.axhline(.5,ls=":",c=gray)
a.plot(u,np.sin(np.pi*u/2)**2,c=blue,alpha=.65,lw=1.7,label="Always 50 cycles")
a.plot(u,logan(u),c=green,lw=2.7,label="Random, up to 50 cycles")
a.scatter([1.5],[.7],color=orange,zorder=4,s=38)
a.text(1.67,.745,"70%",color=orange,weight="bold")
a.set(xlim=(0,5),ylim=(-.015,1.26),yticks=[0,.25,.5,.75,1],xticks=range(6),
      xlabel="Deviation from one unit (%)",ylabel="Alarm probability on that branch")
a.set_title("A fixed delay misses 2% and 4% errors",size=11.5,loc="left",weight="bold",pad=14)
a.legend(loc="upper right",frameon=False,fontsize=9.5,ncols=2,columnspacing=1.)
rows=read("advance-model")
for i,(name,c) in enumerate([("Full on success",blue),("1.5% lost on success",orange)]):
    xx=np.arange(2)+(i-.5)*.345
    vals=[float(rows[2*i+j]["score"]) for j in (1,0)]
    b.bar(xx,vals,width=.33,label=name,color=c)
    for x,y in zip(xx,vals):
        b.text(x,y+.032,f"{y:.3f}",ha="center",color=c,weight="bold")
b.set(xticks=[0,1],xticklabels=["Whole box","Marked pad"],ylim=(0,1.72),yticks=[0,.4,.8,1.2,1.6],
      xlabel="Part whose evolution is controlled",ylabel="Mean score over all launches")
b.set_title("Which part of the receiver turns?",size=11.5,loc="left",weight="bold",pad=14)
b.legend(loc="upper left",frameon=False,fontsize=10)
for ax in (a,b):
    ax.set_axisbelow(True)
    ax.grid(axis="y",alpha=.17)
fig.text(.043,.92,"A small local loss can leave the whole phase unchanged",weight="bold",size=16)
fig.text(.043,.835,"The phase reference advances by the amount expected for one excitation. A mismatch can light the alarm.",color=gray)
fig.text(.043,.044,"Ideal controlled time evolution. Right, the score includes silence and double flags. Both models agree on the earlier escape alarm.",color=gray,size=9.8)
fig.savefig(ROOT/"advance.png",dpi=180)
