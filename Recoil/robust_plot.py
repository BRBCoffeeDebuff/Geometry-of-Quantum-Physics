"""28G. Score on the planned input, counterexamples and phase tolerance."""
import csv
from matplotlib import pyplot as plt
import numpy as np
from check import ROOT
ink,blue,orange,gray,green="#12394c","#355f99","#b74416","#546d7a","#067363"
plt.rcParams.update({"font.size":11,"axes.spines.top":False,"axes.spines.right":False,
                     "text.color":ink,"xtick.color":ink,"ytick.color":ink,
                     "axes.labelcolor":ink,"axes.edgecolor":ink})
def read(s):
    with (ROOT/("robust-"+s+".csv")).open() as f:
        return list(csv.DictReader(f))
cases={r["case"]:float(r["ideal"]) for r in read("data")}
rows=read("scan")
fig=plt.figure(figsize=(13.6,6.25))
fig.text(.063,.897,"A three-party test that allows imperfect symmetry",fontsize=21,weight="bold")
fig.text(.063,.819,"A positive mean rules out every mixture that leaves one register independent of the other two.",fontsize=12.4,color=gray)
gs=fig.add_gridspec(1,2,left=.144,right=.965,wspace=.325,top=.666,bottom=.23)
a,b=[fig.add_subplot(gs[i]) for i in range(2)]
a.set_title("One fixed analyzer",loc="left",fontsize=13,pad=15,weight="bold")
b.set_title("Two ways to lose the signal",loc="left",fontsize=13,pad=15,weight="bold")
labels=("Chosen pulses","Combined errors","Equal pulses","Wrong port labels","Times recorded")
for i,k in enumerate(("primary","combined","equal","wrong_label","logged")):
    v=cases[k]
    color=green if v>0 else gray
    a.barh(4-i,v,color=color,height=.55)
    a.text(v+.015*np.sign(v),4-i,f"{v:+.3f}",va="center",
           ha="left" if v>0 else "right",fontsize=10.1,color=color)
a.set(yticks=range(5),yticklabels=labels[::-1],xlim=(-.56,.282),xlabel="Predicted mean score")
a.axvline(0,color=ink,lw=1.2)
a.grid(axis="x",color="#d1dfe6",alpha=.55)
for key,title,color in (("sd","Independent phase jitter",orange),("angle","Offset on the third pulse",blue)):
    x,y=np.array([(float(r["value"]),float(r["score"])) for r in rows if r["control"]==key]).T
    b.plot(x,y,color=color,lw=2.3,label=title)
    cross=np.interp(0,y[::-1],x[::-1])
    b.scatter(cross,0,color=color,s=45,zorder=4)
    b.text(cross,.021 if key=="sd" else -.036,f"{cross:.2f}",ha="center",color=color)
b.set(xlim=(0,1.02),ylim=(-.233,.16),xlabel="RMS jitter or fixed offset (radians)",ylabel="Predicted mean score")
b.axhline(0,color=ink,lw=1.2)
b.grid(axis="y",color="#d1dfe6",alpha=.55)
b.legend(loc="lower left",frameon=False,fontsize=10)
for ax in (a,b): ax.set_axisbelow(True)
fig.text(.065,.067,"Calculated for three retained registers before readout error. A negative score is inconclusive. The zero line is the biseparable ceiling.",color=gray,fontsize=10.5)
fig.savefig(ROOT/"robust.png",dpi=155,facecolor="white")
