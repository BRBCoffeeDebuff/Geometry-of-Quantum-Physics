"""28I. Two exchange fringes cancel in one readout and reinforce in another."""
import csv
from matplotlib import pyplot as plt
import numpy as np
from check import ROOT

ink,blue,orange,gray,green="#12394c","#355f99","#b74416","#546d7a","#067363"
plt.rcParams.update({"font.size":11,"axes.spines.top":False,"axes.spines.right":False,
                     "text.color":ink,"xtick.color":ink,"ytick.color":ink,
                     "axes.labelcolor":ink,"axes.edgecolor":ink})
with (ROOT/"hidden-phase.csv").open() as f:
    rows=list(csv.DictReader(f))
def col(key):
    return np.array([float(r[key]) for r in rows])

angle=col("angle")/np.pi
score=col("score")
fig=plt.figure(figsize=(13.4,6.25))
fig.text(.066,.899,"A phase that disappears when one register is ignored",fontsize=20,weight="bold")
fig.text(.066,.817,"Three resonant pulses feed the same receiver. Vary only the phase on the third output. Every two-register state stays fixed.",fontsize=11.65,color=gray)
gs=fig.add_gridspec(1,2,left=.075,right=.964,wspace=.34,top=.678,bottom=.248)
a,b=[fig.add_subplot(gs[i]) for i in range(2)]
for ax in (a,b):
    ax.set_xlim(0,2)
    ax.set_xticks([0,.5,1,1.5,2],["0","π/2","π","3π/2","2π"])
    ax.set_xlabel("Phase on register 3 (radians)",labelpad=7)
    ax.axhline(0,color=ink,lw=1.)
a.set_title("Exchange between registers 1 and 3",loc="left",fontsize=13,weight="bold",pad=15)
a.set_ylim(-.406,.406)
a.plot(angle,col("contrast")/2,lw=2.7,color=blue)
a.plot(angle,-col("contrast")/2,lw=2.7,color=orange,ls="--")
a.plot(angle,np.zeros(len(angle)),color=ink,lw=2)
a.text(.01,.331,"2 stayed full",color=blue,weight="bold")
a.text(.01,-.372,"2 transferred",color=orange,weight="bold")
a.text(1.02,.041,"Sum = 0",ha="center",color=ink,weight="bold")
a.set_ylabel("Contribution per triple")
b.set_title("Joint score using all three registers",loc="left",fontsize=13,weight="bold",pad=15)
b.set_ylim(-.97,.253)
b.fill_between(angle,score,0,where=score>=0,color="#99dbc5",interpolate=True)
b.plot(angle,score,lw=2.9,color=green)
b.axhline(score[24],color=gray,ls=(0,(4,3)),lw=1.5)
b.text(.99,score[24]+.046,"Random sign",ha="center",color=gray)
b.text(.98,.055,"Biseparable ceiling",ha="center")
b.scatter([0],[score[0]],color=green,s=45,zorder=4,clip_on=False)
b.text(.04,.144,"+.115",color=green,weight="bold")
b.set_ylabel("Mean score")
fig.text(.067,.063,"All launches count. A positive score certifies genuine three-party entanglement for the trusted analyzer. Negative scores are inconclusive.",fontsize=11,color=gray)
fig.savefig(ROOT/"hidden.png",dpi=165,facecolor="white")
