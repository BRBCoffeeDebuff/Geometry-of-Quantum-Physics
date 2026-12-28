"""A short-gap score versus a bound on the mean input spectrum."""
import numpy as np
from join import ROOT
from matplotlib import pyplot as plt
ink,green,blue,orange,gray="#18374c","#007464","#385b95","#ba4b21","#536a7b"
plt.rcParams.update({"font.size":10.8,"axes.spines.top":False,"axes.spines.right":False,
 "text.color":ink,"xtick.color":ink,"ytick.color":ink,"axes.labelcolor":ink,"axes.edgecolor":ink})
def read(name):
    return np.genfromtxt(ROOT/("gaps-"+name+".csv"),names=True,delimiter=",",encoding="utf8",dtype=None)
fig=plt.figure(figsize=(15.1,6.55))
fig.text(.038,.908,"Very short gaps put a limit on continuous delivery",fontsize=20.5,weight="bold")
fig.text(.038,.831,"A store holding 1.5 units needs at least half a unit between marks. The less time it has, the greater the required power.",fontsize=12,color=gray)
gs=fig.add_gridspec(1,3,left=.068,right=.968,wspace=.37,width_ratios=[1.03,1.11,1.])
a,b,c=[fig.add_subplot(gs[i]) for i in range(3)]
fig.subplots_adjust(top=.685,bottom=.247)
a.set_title("A score for each pair",loc="left",weight="bold",pad=14)
b.set_title("Where the score comes from",loc="left",weight="bold",pad=14)
c.set_title("Average over every launch",loc="left",weight="bold",pad=14)
t=np.geomspace(8.,1.e4,500)
a.loglog(t,.5*np.minimum(500,1/(t/10000+.0002)),color=blue,lw=2.6)
a.text(74,180,"Capped at 250",fontsize=10.2,color=blue)
a.set(xlabel="Measured gap in nanoseconds",ylabel="Score",yticks=[.5,5,50,250],yticklabels=["0.5","5","50","250"],ylim=(.35,440))
a.set_xticks([10,100,1000,10000],["10","100","1,000","10,000"])
a.minorticks_off()
v=read("parts")
for mod,col,label in [("quantum",blue,"Quantum"),("wheel",orange,"Wheel")]:
    df=v[v["model"]==mod]
    b.semilogx(df["high"]*1.e4,np.cumsum(df["contribution"]),lw=2.2,color=col,marker="o",ms=4.8,label=label)
b.set(xlabel="Include gaps up to this many ns",ylabel="Cumulative mean score",ylim=(-.10,4.1))
b.set_xticks([20,100,1000,10000,80000],["20","100","1,000","10,000","80,000"])
b.minorticks_off()
b.legend(loc="center right",frameon=False)
q=read("test")
q=q[q["launches"]==300000]
r=read("design")
bars=c.bar(range(3),q["mean"][[1,0,2]],color=[orange,blue,green],width=.60)
c.bar_label(bars,fmt="%.2f",padding=5,fontsize=10.8)
c.axhline(r["null"],ls="--",color=ink,lw=1.65)
c.text(-.36,2.66,"Limit 2.47",color=ink,fontsize=10.2)
c.set(ylim=(0.,4.2),xticks=[0,1,2],xticklabels=["Wheel","Quantum","Larger\nstore"],ylabel="Mean score")
for ax in [a,b,c]:
    ax.grid(axis="y",lw=.7,color="#d4e0e6")
    ax.set_axisbelow(True)
fig.text(.038,.066,"Illustration at 100 kHz bandwidth. Each model uses 300,000 simulated launches. Missing pairs score zero. The larger store is outside the tested limit.",fontsize=10.6,color=gray)
fig.savefig(ROOT/"gaps.png",dpi=160)
