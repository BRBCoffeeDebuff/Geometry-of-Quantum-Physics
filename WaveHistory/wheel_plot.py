"""Compare the balance at two marks with the known finite Kuiper law and a noisy test."""
import numpy as np
import math
from join import ROOT
from matplotlib import pyplot as plt
ink,green,blue,orange,gray="#18374c","#007464","#385b95","#ba4b21","#536a7b"
plt.rcParams.update({"font.size":10.6,"axes.spines.top":False,"axes.spines.right":False,
 "text.color":ink,"xtick.color":ink,"ytick.color":ink,"axes.labelcolor":ink,"axes.edgecolor":ink})
def read(name):
    return np.genfromtxt(ROOT/("wheel-"+name+".csv"),names=True,delimiter=",",encoding="utf8",dtype=None)
fig=plt.figure(figsize=(15.2,6.65))
fig.text(.042,.918,"Two close marks need a larger store",fontsize=21,weight="bold")
fig.text(.042,.84,"The model receives action continuously and releases one unit per mark. How much must it have held just before the first release?",fontsize=12,color=gray)
gs=fig.add_gridspec(1,3,left=.066,right=.97,wspace=.37,width_ratios=[1.03,1.09,1.03],top=.692,bottom=.245)
a,b,c=[fig.add_subplot(gs[i]) for i in range(3)]
a.set_title("Two marks, one tenth apart",loc="left",weight="bold",pad=16)
b.set_title("Which records fit?",loc="left",weight="bold",pad=16)
c.set_title("Simulated short gaps",loc="left",weight="bold",pad=16)
a.plot([0,.1,.1,.2,.2,1],[1.6,1.8,.8,1,0,1.6],color=green,lw=2.7)
a.plot([.1,.2],[1.8,1],ls="",marker="o",markersize=6,color=green)
a.axhline(1.5,color=orange,lw=1.4,ls="--")
a.text(.97,1.58,"Limit of 1.5 units",ha="right",color=orange,fontsize=10)
a.annotate("Needs 1.8",(.1,1.8),(.32,2.01),fontsize=10.5,
           arrowprops=dict(arrowstyle="->",color=gray))
a.set(xlim=(-.02,1.01),ylim=(-.025,2.2),xlabel="Fraction of pulse delivered",ylabel="Stored action in units",yticks=[0,.5,1,1.5,2])
u=read("feasibility")
s=np.linspace(1.,2.,100)
for n,col,pos in [(2,green,.5),(3,blue,.25),(5,orange,.11)]:
    sub=u[(u['n']==n)&(u['launches']==200000)]
    b.plot(s,100*math.factorial(n)*((s-1.)/n)**(n-1),lw=2.35,color=col,label=f"{n} marks")
    b.scatter(sub['store'],100*sub["observed"],s=37,color=col,edgecolors="white",lw=.55,zorder=4)
b.legend(loc="upper left",frameon=False)
b.set(xlabel="Storage capacity in units",ylabel="Feasible quantum records (%)",xticks=[1.,1.25,1.5,1.75,2.])
t=read("test")[:3]
bars=c.bar(np.arange(3),100*t["rate"],width=.62,color=[orange,blue,green])
labels=c.bar_label(bars,fmt="%.2f%%",padding=5,color=ink,fontsize=10.4)
labels[0].set_position((0,24))
c.axhline(1.5,color=orange,lw=1.4,ls="--")
c.text(.055,.24,"1.5% cap",fontsize=9.8,transform=c.transAxes,color=orange)
c.set(ylim=(0,23),ylabel="All launches scoring a short gap (%)",xticks=np.arange(3),xticklabels=["Wheel","Quantum","Larger\nstore"])
for ax in [a,b,c]:
    ax.grid(axis="y",lw=.7,color="#d4e0e6")
    ax.set_axisbelow(True)
fig.text(.042,.077,"Middle   Exact curves and 200,000 ideal records per number of marks.   Right   10,000 simulated launches per model, including loss and false marks.",fontsize=10.6,color=gray)
fig.savefig(ROOT/"wheel.png",dpi=160)
