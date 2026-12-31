"""Locality, detector weights and two readings on the same pulses."""
import csv
from pathlib import Path
from matplotlib import pyplot as plt
import numpy as np

ROOT=Path(__file__).resolve().parent


def rows(name):
    with (ROOT/f"{name}.csv").open() as f:
        return list(csv.DictReader(f))


ink="#16334a"
teal="#007b73"
coral="#b84920"
blue="#4257a1"
plt.rcParams.update({"font.size":11,"axes.spines.top":False,"axes.spines.right":False,
                     "text.color":ink,"xtick.color":ink,"ytick.color":ink,
                     "axes.labelcolor":ink,"axes.edgecolor":"#9caebb"})
fig,aa=plt.subplots(1,3,figsize=(14.5,5.25))
fig.subplots_adjust(top=.73,left=.053,bottom=.235,right=.98,wspace=.31)
fig.text(.05,.91,"Can the two circular polarizations carry different weights?",weight="bold",fontsize=19)
fig.text(.05,.83,"Local measurements can match four unequal weights exactly. The models disagree when we change the frequency or the test.",fontsize=11.7)
fit=rows("light-fit")
k=np.array([float(r["signed_k"]) for r in fit])
ax=aa[0]
ax.set_title("1   Four matching readings",pad=12,loc="left",weight="bold",fontsize=13)
ax.plot(k,[float(r["local"]) for r in fit],color=teal,lw=2.5,label="Local polynomial")
ax.plot([-3,0,0,3],[.5,.5,1.5,1.5],color=coral,ls="--",lw=2.2,label="Unequal constants")
for r in fit:
    if int(r["fitted"]):
        ax.scatter(float(r["signed_k"]),float(r["local"]),s=53,color=ink,zorder=4)
ax.set(xlim=(-2.38,2.38),ylim=(0,3.3),xlabel="Signed wave number",ylabel="Field weight")
ax.legend(frameon=False,fontsize=10,loc="upper left")
ax=aa[1]
ax.set_title("2   Try a higher frequency",pad=12,loc="left",weight="bold",fontsize=13)
cs=[teal,coral]
b=ax.bar([0,1],[float(fit[-1][key]) for key in ["local","piecewise"]],color=cs,width=.55)
ax.bar_label(b,fmt="%.1f",padding=4,weight="bold")
ax.set(xticks=[0,1],xticklabels=["Local\npolynomial","Unequal\nconstants"],ylim=(0,20),ylabel="Weight at signed wave number +3")
ax=aa[2]
ax.set_title("3   Probe separated regions",pad=12,loc="left",weight="bold",fontsize=13)
profiles=rows("light-profile")
for model,key,label,col,ls in [("ordinary","electric_cov","Ordinary correlation",blue,"-"),
                               ("unequal","Kxx","Unequal response",coral,"--"),
                               ("ordinary","Kxx","Ordinary response",teal,"-")]:
    r=[v for v in profiles if v["model"]==model and float(v["d"])>=2]
    ax.plot([float(v["d"]) for v in r],[float(v[key]) for v in r],color=col,lw=3 if col==blue else 2.3,
            ls=ls,label=label)
ax.legend(frameon=False,fontsize=9.5,loc="lower right")
ax.set(xlim=(2,5),ylim=(-.06,.004),xlabel="Center spacing in half-widths",ylabel="Same-axis coefficient")
fig.text(.05,.048,"The blue and dashed curves coincide for the chosen imbalance. Ordinary fields have correlated fluctuations and zero spacelike response.",fontsize=11)
fig.savefig(ROOT/"light.png",dpi=170)
