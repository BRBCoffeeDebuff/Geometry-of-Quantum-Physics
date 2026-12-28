"""How a small angle can matter much more on an independent direction."""
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np
from regions import ROOT

def data(name):
    return np.genfromtxt(ROOT/("event-"+name+".csv"),delimiter=",",names=True,dtype=None,encoding="utf8")

ink,green,blue,orange,gray="#18374c","#007464","#385b95","#ba4b21","#536a7b"
plt.rcParams.update({"font.size":10.4,"axes.spines.top":False,"axes.spines.right":False,
    "text.color":ink,"xtick.color":ink,"ytick.color":ink,"axes.labelcolor":ink,"axes.edgecolor":ink})
fig=plt.figure(figsize=(15.,6.28))
grid=fig.add_gridspec(1,3,width_ratios=[1,1,.83],left=.061,right=.968,bottom=.244,top=.70,wspace=.349)
a,b,c=[fig.add_subplot(grid[i]) for i in range(3)]
fig.text(.035,.90,"A small turn can hide in the average",size=21,weight="bold")
fig.text(.035,.827,"Match the input direction and the error starts quadratically. Look across it and the probability shifts to first order.",size=12.1,color=gray)
x=np.linspace(0,(np.sqrt(17)/2-2)**2*2/3,301)
h=data("holdouts")
h=h[h["in_range"]==1]
a.plot(x,np.sqrt(1.5*x),color=green,lw=2.8,label="Sharp limit")
a.scatter(h["mean"],h["fine"],s=16,c=blue,alpha=.6,label="Random channels")
a.scatter([.04**2*2/3],[.04],c=orange,s=66,zorder=4)
a.annotate("4 points",(.04**2*2/3,.04),xytext=(.00124,.031),color=orange,weight="bold")
a.set(xlim=(-.00004,.00262),ylim=(-.001,.065),xlabel="Matched error",ylabel="Change in one probability")
a.set_xticks([0,.001,.002,.0025])
a.xaxis.set_major_formatter(PercentFormatter(1,2))
a.legend(frameon=False,loc="lower right",fontsize=9)
a.set_title("Where the limit is sharp",loc="left",weight="bold",pad=14)
for k,label,color in (("rotation","Rotation",green),("damping","Damping",blue),("escape","Transfer to higher spin",orange)):
    d=data("models")
    d=d[d["channel"]==k]
    b.plot(d["measured_mean"],d["max_found"],color=color,lw=2.5,label=label)
b.set(xlim=(0,.68),ylim=(0,1.05),xlabel="Matched error",ylabel="Largest change found")
b.xaxis.set_major_formatter(PercentFormatter(1,0))
b.legend(frameon=False,loc="lower right",fontsize=9)
b.set_title("Where it breaks",loc="left",weight="bold",pad=14)
d=data("counts")
c.bar([0,1],d["deviation_upper"],color=[green,orange],width=.61)
c.axhline(.05,ls="--",color=gray,lw=1.6)
for i,y in enumerate(d["deviation_upper"]):
    c.text(i,y+.002,f"{100*y:.2f}%",ha="center",weight="bold")
c.set(ylim=(0,.065),xticks=[0,1],xticklabels=["Ideal\n0 errors","Rotated\n35 errors"],ylabel="Upper limit on the change",xlim=(-.64,1.64))
c.text(-.54,.0518,"5% target",color=gray,size=9.5)
c.set_title("30,000 simulated checks",loc="left",weight="bold",pad=14)
for ax in (a,b,c):
    ax.yaxis.set_major_formatter(PercentFormatter(1,0))
    ax.grid(axis="y",color="#d4e0e6",lw=.8)
    ax.set_axisbelow(True)
fig.text(.035,.093,"A rotation reaches the limit at low error. At large error, sending one input to the wrong output can do worse.",size=11.1)
fig.text(.035,.046,"Limits use four simultaneous confidence statements at 99% family coverage and a 0.02 percentage point bias allowance per rate.",size=10.5,color=gray)
fig.savefig(ROOT/"event.png",dpi=170,facecolor="white")
