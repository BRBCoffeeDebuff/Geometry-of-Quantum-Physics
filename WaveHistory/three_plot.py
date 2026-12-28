"""An arrow, a triangle score, and the signal that nearly disappears."""
import numpy as np
from matplotlib import pyplot as plt
from matplotlib.ticker import PercentFormatter
from join import ROOT
from three import AX,dirs,design,tent,average,bound
ink,green,blue,orange,gray="#18374c","#007464","#385b95","#ba4b21","#536a7b"
plt.rcParams.update({"font.size":10.6,"axes.spines.top":False,"axes.spines.right":False,
 "text.color":ink,"xtick.color":ink,"ytick.color":ink,"axes.labelcolor":ink,"axes.edgecolor":ink})
fig=plt.figure(figsize=(15.5,6.5))
fig.text(.038,.92,"Three readings that cannot all be near the peak",fontsize=21,weight="bold")
fig.text(.038,.831,"Imagine the same arrow along three axes. In the experiment, only one randomly chosen axis is measured on each launch.",fontsize=12,color=gray)
gs=fig.add_gridspec(1,3,left=.04,right=.968,wspace=.36,width_ratios=[.89,1.,1.23],top=.686,bottom=.262)
a,b,c=[fig.add_subplot(gs[i]) for i in range(3)]
a.set_title("The three shadows",loc="left",weight="bold",pad=14)
b.set_title("Score of one reading",loc="left",weight="bold",pad=14)
c.set_title("Mean for one surviving excitation or vacuum",loc="left",weight="bold",pad=14,fontsize=11.7)
for j,v in enumerate(dirs(AX)):
    a.plot(*np.array([-1.11*v,1.21*v]).T,color="#bdd1df",lw=1.3)
    a.annotate("",xy=1.19*v,xytext=.99*v,arrowprops=dict(arrowstyle="-|>",color=gray,lw=1))
    end=v*v[0]
    a.plot([1,end[0]],[0,end[1]],ls="--",color=gray,lw=1.1)
    if j:
        a.plot([0,end[0]],[0,end[1]],color=orange,lw=3.5,zorder=3)
a.annotate("",xy=(1,0),xytext=(0,0),arrowprops=dict(arrowstyle="-|>",color=green,lw=3.2,shrinkA=0,shrinkB=0))
a.scatter([0],[0],s=28,color=ink,zorder=5)
a.text(1.17,.09,"+1",ha="center",color=green,weight="bold")
for j in (-1,1):
    a.text(.55,.48*j,"−½",color=orange,weight="bold",va="center")
a.text(0,-1.31,"+1 − ½ − ½  =  0",ha="center",weight="bold")
a.set(xlim=(-1.3,1.38),ylim=(-1.46,1.2))
a.set_aspect("equal")
a.axis("off")
x=np.linspace(0,2.4,481)
b.plot(x,tent(x,1.),color=blue,lw=2.8)
b.scatter([.5,1],[.5,1],color=[orange,green],zorder=4,s=48)
b.text(1.15,1.00,"One full point",color=green,fontsize=10)
b.text(.59,.41,"Two half points",color=orange,fontsize=10)
b.set(xlabel="Absolute reading / peak position",ylabel="Score",xticks=[0,.5,1,1.5,2],ylim=(-.01,1.16),xlim=(0,2.4))
s=design()
eff=np.linspace(.88,1.,501)
c.plot(eff,average(s,eff),color=blue,lw=2.8)
c.axhline(2/3,color=green,ls="--",lw=1.9)
top=bound(s,.01,.001)
c.axhline(top,color=orange,ls="--",lw=1.9)
c.text(.881,.6677,"Exact axes",color=green,fontsize=10)
c.text(.881,top+.0012,"Allowed readout and angle error",color=orange,fontsize=10)
c.scatter([.95],[average(s,.95)],color=blue,s=43,zorder=3)
c.annotate("Gap at 95%\n0.000021",xy=(.95,average(s,.95)),xytext=(.957,.651),
           arrowprops=dict(arrowstyle="->",color=gray),color=blue,fontsize=10)
c.set(xlabel="Survival of the excitation",ylabel="Mean score",xticks=[.88,.9,.925,.95,.975,1.0],xlim=(.878,1.002),ylim=(.645,.682))
c.xaxis.set_major_formatter(PercentFormatter(1,1))
for ax in [b,c]:
    ax.grid(axis="y",lw=.7,color="#d4e0e6")
    ax.set_axisbelow(True)
fig.text(.038,.078,"The perfect classical limit is two points in total, or ⅔ on average. With the planned tolerances, the 95% example falls below the allowed classical mean.",fontsize=11,color=gray)
fig.savefig(ROOT/"three.png",dpi=160)
