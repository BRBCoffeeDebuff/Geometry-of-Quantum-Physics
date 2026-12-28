"""Render first-click probabilities, including all trials in the denominator."""
import csv
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

ROOT=Path(__file__).resolve().parent
def load(name):
    with (ROOT/f"timing-{name}.csv").open() as f:
        return list(csv.DictReader(f))

data=load("tags")
change=np.zeros((4,4))
for r in data:
    if r["shape"]=="alternating" and r["device"]=="ideal" and "none" not in (r["left_ns"],r["right_ns"]):
        i,j=(int(float(r[x+"_ns"])/3) for x in ("left","right"))
        change[i,j]+=(1 if r["polarization"]=="parallel" else -1)*100*float(r["prob"])
tests={r["device"]:r for r in load("contrast") if r["shape"]=="alternating"}
assert abs(change.sum())<1e-9
ink="#16334a"
teal="#007e76"
coral="#b64a27"
plt.rcParams.update({"font.size":11,"axes.spines.top":False,"axes.spines.right":False,
    "text.color":ink,"xtick.color":ink,"ytick.color":ink,"axes.labelcolor":ink,
    "axes.edgecolor":"#9caebb"})
fig,aa=plt.subplots(1,3,figsize=(14.4,5.05),gridspec_kw={"width_ratios":[1,1,1.2]})
fig.subplots_adjust(top=.74,left=.052,bottom=.21,right=.985,wspace=.31)
fig.text(.05,.91,"Can the same photons appear to bunch and separate?",weight="bold",fontsize=20)
fig.text(.05,.84,"Parallel minus labeled inputs, per 100 launches   /   Four pulses at 3 ns intervals with alternating relative signs",fontsize=12)
ax=aa[0]
ax.set_title("1   Where the counts move",loc="left",weight="bold",pad=12,fontsize=13)
ax.imshow(change,cmap="PuOr_r",vmin=-7,vmax=7)
for (i,j),z in np.ndenumerate(change):
    if abs(i-j)<=1:
        ax.add_patch(Rectangle((j-.49,i-.49),.98,.98,fill=False,edgecolor=ink,lw=1.6))
    ax.text(j,i,f"{z:+.2f}",ha="center",va="center",color="white" if abs(z)>4 else ink,fontsize=10)
for set_ticks in [ax.set_xticks,ax.set_yticks]:
    set_ticks(range(4),[0,3,6,9])
ax.set_xlabel("Right time (ns)")
ax.set_ylabel("Left time (ns)")
ax=aa[1]
ax.set_title("2   How much each pair counts",loc="left",weight="bold",pad=12,fontsize=13)
ax.plot([0,4.5,4.5,9],[1,1,0,0],color=coral,label="Hard cutoff",lw=2.6)
ax.plot([0,4.5,9],[1,0,0],color=teal,label="Triangle",lw=2.6,ls="--")
ax.scatter([0,3,6,9],[1,1,0,0],color=coral,zorder=4,s=45)
ax.scatter([0,3,6,9],[1,1/3,0,0],edgecolor=teal,facecolor="none",zorder=5,s=110,lw=1.7)
ax.set(xticks=[0,3,4.5,6,9],ylim=(-.06,1.12),xlabel="Absolute time difference (ns)")
ax.legend(frameon=False,loc="center right",bbox_to_anchor=(1,.66),fontsize=10)
ax=aa[2]
ax.set_title("3   Change per 100 launches",loc="left",weight="bold",pad=12,fontsize=13)
ax.axhline(0,color=ink,lw=1)
for sign,wt,c in [(-1,"hard",coral),(1,"triangle",teal)]:
    y=[float(tests[case][wt])*100 for case in ["ideal","nominal","offset"]]
    bars=ax.bar(np.arange(3)+sign*.185,y,.34,color=c)
    ax.bar_label(bars,labels=[f"{v:+.2f}" for v in y],padding=3,fontsize=10)
ax.set(ylim=(-8.8,10.5),xticks=np.arange(3),xticklabels=["Ideal","With losses\nand jitter","Also shift one\nclock by 3 ns"])
ax.spines["bottom"].set_visible(False)
ax.tick_params(axis="x",length=0)
fig.text(.05,.045,"Outlined cells pass the ideal hard cutoff. With all times included, the total coincidence change is zero in each case.",fontsize=11)
fig.savefig(ROOT/"timing.png",dpi=170)
