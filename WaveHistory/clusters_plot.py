"""Time scales and count bursts induced by a weak coherent pulse."""
import numpy as np
from join import ROOT
from matplotlib import pyplot as plt
ink,green,blue,orange,gray="#18374c","#007464","#385b95","#ba4b21","#536a7b"
plt.rcParams.update({"font.size":10.7,"axes.spines.top":False,"axes.spines.right":False,
 "text.color":ink,"xtick.color":ink,"ytick.color":ink,"axes.labelcolor":ink,"axes.edgecolor":ink})
def read(name):
    return np.genfromtxt(ROOT/("clusters-"+name+".csv"),names=True,delimiter=",",encoding="utf8",dtype=None)
fig=plt.figure(figsize=(14.4,6.4))
fig.text(.045,.914,"A long, weak pulse gives rare clusters time to appear",fontsize=20,weight="bold")
fig.text(.045,.831,"Divide a 12 ms gate into 12,000 windows of one microsecond each. Count windows containing four or more marks.",fontsize=12,color=gray)
gs=fig.add_gridspec(1,2,left=.084,right=.973,wspace=.30,width_ratios=[1.05,1.])
fig.subplots_adjust(top=.683,bottom=.255)
a,b=[fig.add_subplot(gs[i]) for i in range(2)]
a.set_title("Windows with four or more marks",loc="left",weight="bold",pad=16)
b.set_title("Chance of reaching twelve windows",loc="left",weight="bold",pad=16)
s=read("gates")
for x,(model,col) in enumerate([("wheel",orange),("coherent",blue),("powered",green),("slow",gray)]):
    y=s[s["model"]==model]["four_up"]
    a.scatter(x+np.linspace(-.245,.245,len(y)),y,s=12,color=col,alpha=.52,linewidths=0)
    a.plot([x-.26,x+.26],[y.mean()]*2,color=ink,lw=2.3)
a.axhline(12,color=orange,ls="--",lw=1.5)
a.text(.32,15.5,"Twelve windows",color=orange,fontsize=9.5)
a.set(xticks=range(4),xticklabels=["Wheel","Coherent","Powered","Slow\nrecovery"],ylabel="Qualifying windows per launch",ylim=(-3,70))
u=read("duration")
v=read("design")
b.plot(u["milliseconds"],100*u["chance"],color=blue,lw=2.2,marker="o",markersize=5)
b.errorbar([12,12],[100*v["lower"],100*v["store_upper"]],fmt="o",color=green,ms=8,zorder=5)
b.plot([12,12],[100*v["lower"],100*v["store_upper"]],color=green,lw=2.)
b.text(13,86,"At least 96.4%\nCounting model",color=green,va="center")
b.text(13,49,"At most 50.2%\nTwo-unit store",color=green,va="center")
b.text(.15,87,"Ideal bound\nat fixed peak flux",color=blue,fontsize=10.)
b.set(xticks=[0,4,8,12,16,20,24],ylabel="Launch probability (%)",xlabel="Gate length in milliseconds",ylim=(-3,106))
for ax in [a,b]:
    ax.grid(axis="y",lw=.7,color="#d4e0e6")
    ax.set_axisbelow(True)
fig.text(.045,.067,"Left   128 simulated launches per model. Dark lines show the means.   Right   Green limits include the stated calibration errors at 12 ms.",fontsize=10.6,color=gray)
fig.savefig(ROOT/"clusters.png",dpi=160)
