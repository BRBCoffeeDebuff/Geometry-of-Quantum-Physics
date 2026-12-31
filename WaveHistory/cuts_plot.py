"""Power missed by cardinal phase tests."""
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import PercentFormatter
from join import ROOT

ink,green,blue,orange,gray="#18374c","#007464","#385b95","#ba4b21","#536a7b"
plt.rcParams.update({"font.size":10.8,"axes.spines.top":False,"axes.spines.right":False,
 "text.color":ink,"xtick.color":ink,"ytick.color":ink,"axes.labelcolor":ink,"axes.edgecolor":ink})
fig=plt.figure(figsize=(13.,5.85))
fig.text(.05,.898,"Four phase checks can miss the entire pattern",size=20,weight="bold")
fig.text(.05,.813,"The ordinary guide and the trial cost give identical results at every quarter turn. Move the input phase by one thirty-second of a turn.",size=11.7,color=gray)
a=fig.add_axes([.08,.242,.56,.46])
b=fig.add_axes([.735,.242,.224,.46])
r=np.genfromtxt(ROOT/"cuts-phase.csv",delimiter=",",names=True)
d=r[r["k"]==4]
a.plot(np.r_[d["x"]/(2*np.pi),1],np.r_[d["visible_power"],.5],lw=2.5,color=green,label="Trial cost")
a.axhline(.5,color=blue,ls="--",lw=1.9,label="Unchanged phase")
a.scatter(np.arange(4)/4,[.5]*4,facecolor="white",s=72,edgecolor=blue,lw=2,zorder=4)
p=np.genfromtxt(ROOT/"cuts-test.csv",delimiter=",",names=True)
a.scatter([1/32],[p["rate"]],s=68,color=orange,zorder=6)
a.set(ylim=(.445,.56),xlim=(-.02,1.02),xticks=[0,.25,.50,.75,1],xlabel="Input phase in turns",ylabel="Upper power fraction")
a.xaxis.set_ticklabels(["0","¼","½","¾","1"])
a.legend(loc="upper center",bbox_to_anchor=(.5,1.166),ncol=2,frameon=False,fontsize=10.2)
b.errorbar([0],[p["observed"]],yerr=[[p["observed"]-p["low"]],[p["high"]-p["observed"]]],fmt="o",color=orange,lw=2.8,capsize=6)
b.axhline(.5,color=blue,ls="--",lw=1.9)
b.axhline(p["rate"],color=green,lw=1.7,zorder=1)
b.text(.14,.502,"50.00%",color=blue,weight="bold")
b.text(.14,.469,"47.56%",color=green,weight="bold")
b.set(ylim=(.45,.515),xlim=(-.75,.95),xticks=[],xlabel="Simulated 99% interval")
b.set_title("At 1/32 of a turn",weight="bold",pad=11)
for ax in (a,b):
    ax.yaxis.set_major_formatter(PercentFormatter(1,0))
    ax.grid(axis="y",color="#d4e0e6",lw=.8)
    ax.set_axisbelow(True)
fig.text(.05,.058,"Each trial compares the outgoing phase with the prepared one. A change common to both arms would stay invisible in this measurement.",size=10.8,color=gray)
fig.savefig(ROOT/"cuts.png",dpi=165,facecolor="white")
