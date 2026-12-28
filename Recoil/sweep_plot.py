"""28J. The frequency sweep compared with a deliberate two-register sign gate."""
import csv
import numpy as np
from matplotlib import pyplot as plt
from check import ROOT
ink,blue,orange,gray,green="#12394c","#355f99","#b74416","#546d7a","#067363"
plt.rcParams.update({"font.size":11,"axes.spines.top":False,"axes.spines.right":False,
                     "text.color":ink,"xtick.color":ink,"ytick.color":ink,
                     "axes.labelcolor":ink,"axes.edgecolor":ink})
def read(s):
    with (ROOT/("sweep-"+s+".csv")).open() as f:
        return list(csv.DictReader(f))
data={r["case"]:r for r in read("data")}
fig=plt.figure(figsize=(13.4,6.3))
fig.text(.067,.899,"Changing the duration never makes this score positive",fontsize=19.8,weight="bold")
fig.text(.067,.815,"Each launch sweeps through resonance. The control adds a sign flip only when the first two sources both transferred.",fontsize=11.8,color=gray)
gs=fig.add_gridspec(1,2,left=.075,right=.97,wspace=.305,top=.68,bottom=.257)
a,b=[fig.add_subplot(gs[i]) for i in range(2)]
for ax in (a,b):
    ax.axhline(0,color=ink,lw=1)
    ax.set_ylabel("Joint score")
    ax.set_ylim(-.74,.192)
    ax.set_yticks([-.6,-.4,-.2,0,.1])
a.set_title("Best among sampled durations",loc="left",weight="bold",pad=14,fontsize=13)
b.set_title("Same durations, different gate",loc="left",weight="bold",pad=14,fontsize=13)
phase=np.linspace(0,2*np.pi,241)
for i,(name,col,style) in enumerate([("no_gate",blue,"-"),("controlled_sign",orange,"--")]):
    rows=read("grid-"+str(i))
    t,y=np.array([[float(r[k]) for k in ("C","peak")] for r in rows]).T
    a.plot(t,y,color=col,ls=style,lw=2.6)
    r=data[name]
    peak,delta,fixed=[float(r[k]) for k in ("peak","phase","fixed")]
    amp=(peak-fixed)/(1-np.cos(delta))
    b.plot(phase/np.pi,peak+amp*(np.cos(phase-delta)-1),color=col,ls=style,lw=2.6)
a.set_xlim(0,40)
a.set_ylim(-.56,.192)
a.set_xlabel("Third duration (sweep units)",labelpad=7)
a.text(11,.126,"With gate",color=orange,weight="bold",ha="center")
a.text(24,-.217,"Sweep alone",color=blue,weight="bold")
a.annotate("−.081",xy=(11,-.081),xytext=(14.2,-.09),color=blue,arrowprops=dict(arrowstyle="-",color=blue))
b.set_xlim(0,2)
b.set_ylim(-.95,.20)
b.set_yticks([-.8,-.6,-.4,-.2,0,.1])
b.set_xticks([0,.5,1,1.5,2],["0","π/2","π","3π/2","2π"])
b.set_xlabel("Last phase shift (radians)",labelpad=7)
b.text(.43,.124,"+.098",color=orange,ha="center",weight="bold")
b.text(.68,-.255,"−.289",color=blue,ha="center",weight="bold")
b.text(1.85,.076,"3.5, 3.25, 10.5",ha="right",color=gray)
fig.text(.067,.068,"Each curve on the left uses 4,096,000 triples and optimizes the last phase. A separate proof bounds the sweep alone below −.01 at all durations.",fontsize=10.85,color=gray)
fig.savefig(ROOT/"sweep.png",dpi=165,facecolor="white")
