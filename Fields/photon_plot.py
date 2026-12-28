"""Display only data from the continuum, circuit replay and homodyne checks."""
import csv
from pathlib import Path
from matplotlib import pyplot as plt
import numpy as np

ROOT=Path(__file__).resolve().parent


def table(name):
    with (ROOT/f"photon-{name}.csv").open() as f:
        return list(csv.DictReader(f))


ink="#17334a"
green="#007867"
red="#b64a25"
blue="#4c59aa"
plt.rcParams.update({"font.size":11,"axes.spines.top":False,"axes.spines.right":False,
                     "text.color":ink,"xtick.color":ink,"ytick.color":ink,
                     "axes.labelcolor":ink,"axes.edgecolor":"#9caebb"})
fig,aa=plt.subplots(1,3,figsize=(14.8,5.45),gridspec_kw={"width_ratios":[1.1,1.24,.85]})
fig.subplots_adjust(top=.73,left=.058,bottom=.245,right=.98,wspace=.32)
fig.text(.05,.91,"How much energy can one photon leave in a resonator?",weight="bold",fontsize=19)
fig.text(.05,.834,"Temporary storage in a permanently connected circuit  /  Arrival time and wave shape are optimized without a sharp start.",fontsize=11.7)
for ax,title in zip(aa,["1   The storage limit","2   Replay two classical waves","3   Tell the inputs apart"]):
    ax.set_title(title,pad=12,loc="left",weight="bold",fontsize=13)
ax=aa[0]
r=table("envelope")
ax.plot([float(t["Y"]) for t in r],[100*float(t["envelope"]) for t in r],color=ink,lw=2.3)
for e,c,m in [(1,green,"o"),(2,red,"s")]:
    d=[v for v in table("optima") if float(v["mean"])==e]
    ax.scatter([float(t["Y"]) for t in d],[100*float(t["fraction"]) for t in d],color=c,s=48,
               label=f"Mean frequency {e} × resonance",marker=m,zorder=4)
ax.text(.82,93,"Ceiling over energies",fontsize=10,color=ink)
ax.annotate("87.73%",(.4,87.73),(.14,73),color=green,weight="bold",fontsize=10,
            arrowprops={"arrowstyle":"-","color":green})
ax.set(xlabel="Damping rate / resonance frequency",ylabel="Stored fraction  (%)",ylim=(22,103),xlim=(0,2))
ax.legend(frameon=False,fontsize=9.4,loc="lower left")
ax=aa[1]
t=table("trace")
for k,c,l in [("phase0",blue,"Phase 0"),("phase90",red,"Quarter turn"),("single",green,"One photon = average")]:
    ax.plot([float(a["t"]) for a in t],[100*float(a[k]) for a in t],label=l,color=c,
            ls="-" if k=="single" else "--",lw=2.65 if k=="single" else 1.65)
ax.set(xlim=(-5,5),ylim=(-2,124),xlabel="Time in inverse resonance units",ylabel="Stored fraction  (%)")
ax.legend(frameon=False,fontsize=9.2,loc="upper center",ncol=2,columnspacing=.9,handlelength=1.4,bbox_to_anchor=(.5,1.04))
ax=aa[2]
d=[t for t in table("meter") if t["eta"]=="0.8" and t["input"]!="contaminated"]
vals=[float(t["score"]) for t in d]
bars=ax.bar(range(2),vals,.55,color=[green,blue])
ax.set(xticks=range(2),xticklabels=["One photon","Coherent,\nrandom phase"],ylim=(-.39,.008),
       ylabel="Mean cosine score")
ax.bar_label(bars,fmt="%.3f",padding=4,weight="bold",fontsize=11)
ax.axhline(0,color=ink,lw=.7)
fig.text(.05,.057,"The replay uses frequencies from 0.1 to 10 times resonance. The final readout uses 80% efficiency. Both inputs give the same quadrature variance.",fontsize=10.7)
fig.savefig(ROOT/"photon.png",dpi=170)
