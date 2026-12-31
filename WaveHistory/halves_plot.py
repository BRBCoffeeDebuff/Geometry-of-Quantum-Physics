"""Chart the chronological response and three tests of conditional rescaling."""
from join import ROOT
import numpy as np
from matplotlib import pyplot as plt

ink,green,blue,orange,gray="#18374c","#007464","#385b95","#ba4b21","#536a7b"
plt.rcParams.update({"font.size":10.7,"axes.spines.top":False,"axes.spines.right":False,
 "text.color":ink,"xtick.color":ink,"ytick.color":ink,"axes.labelcolor":ink,"axes.edgecolor":ink})
def read(name):
    return np.genfromtxt(ROOT/("halves-"+name+".csv"),names=True,delimiter=",",encoding="utf8",dtype=None)
fig=plt.figure(figsize=(14.1,6.3))
fig.text(.047,.913,"Does the same rule work inside part of a pulse?",fontsize=20,weight="bold")
fig.text(.047,.832,"Each launch leaves one record in 16 equal windows. A detector that favors late times can pass both half tests.",fontsize=12,color=gray)
gs=fig.add_gridspec(1,2,left=.085,right=.96,wspace=.29,width_ratios=[1.12,1.03],top=.68,bottom=.23)
a,b=[fig.add_subplot(gs[i]) for i in range(2)]
a.set_title("Chance of a record by each cut",loc="left",weight="bold",pad=15)
b.set_title("Which tests expose the bias?",loc="left",weight="bold",pad=15)
w=read("bins")
t=read("tests")
colors=[green,orange,blue]
names=["Equal weights","Biased halves","Two thresholds"]
for i,(mode,c,label) in enumerate(zip(["uniform","biased","pair"],colors,names)):
    f=w[w['model']==mode]
    a.plot(np.arange(17),100*np.r_[0.,f["exact"]],label=label,lw=2.1,color=c)
    a.scatter(np.arange(1,17),100*f["empirical"],s=29,edgecolors="white",linewidth=.55,color=c,zorder=3)
    u=t[(t["n"]==100000)&(t["model"]==mode)][0]
    v=100*np.abs([u["left_obs"],u["right_obs"],u["defect_obs"]])
    bars=b.bar(np.arange(3)+.23*(i-1), v, width=.20, color=c)
    b.bar_label(bars,fmt="%.2f",fontsize=9,padding=3)
a.legend(loc='upper left',frameon=False,fontsize=10)
a.set(xlabel="Windows elapsed",ylabel="Cumulative chance (%)",xticks=[0,4,8,9,12,16],yticks=[0,25,50,75,100])
b.axhline(100*u["threshold"],lw=1.5,ls="--",color=gray)
b.text(-.38,2.51,"Rejection threshold",color=gray,fontsize=9.6)
b.set(ylabel="Absolute error (percentage points)",xticks=[0,1,2],xticklabels=["First half","Second half","Three quarters"],ylim=(0,14))
for ax in (a,b):
    ax.grid(axis="y",lw=.7,color="#d4e0e6")
    ax.set_axisbelow(True)
fig.text(.047,.058,"Lines show exact chances at the cuts. Dots and bars use 100,000 simulated launches per rule. Bars use the same colors as the lines.",color=gray,fontsize=10.4)
fig.savefig(ROOT/"halves.png",dpi=160)
