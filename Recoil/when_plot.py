"""28D. Time readout and exact separability boundary."""
import csv
from math import pi, sqrt
import numpy as np
from matplotlib import pyplot as plt
from matplotlib.ticker import PercentFormatter
from check import ROOT
ink, blue, orange, gray, green = "#12394c", "#355f99", "#b74416", "#546d7a", "#067363"
plt.rcParams.update({"font.size":11, "axes.spines.top":False, "axes.spines.right":False,
                     "text.color":ink, "xtick.color":ink, "ytick.color":ink,
                     "axes.labelcolor":ink, "axes.edgecolor":ink})
def load(name):
    with (ROOT/("when-"+name+".csv")).open() as f:
        return list(csv.DictReader(f))
rows, scan = load("data"), load("scan")
fig = plt.figure(figsize=(13.8,6.2))
fig.text(.065,.9,"What if we keep the two possible times coherent?",fontsize=20,weight="bold")
fig.text(.065,.824,"Two fresh sources meet the same two oscillators. The first pulse transfers half the time.",fontsize=12.5,color=gray)
gs = fig.add_gridspec(1,2,left=.073,right=.965,wspace=.26,top=.68,bottom=.252,width_ratios=(1.18,1))
a,b = [fig.add_subplot(gs[i]) for i in range(2)]
a.set_title("When the launches become entangled",loc="left",fontsize=13,pad=13,weight="bold")
b.set_title("At the marked pulse",loc="left",fontsize=13,pad=13,weight="bold")
x = np.array([float(r["second"]) for r in scan])
y = np.array([2*float(r["late"]) for r in scan])
z = np.array([2*float(r["both"]) for r in scan])
a.fill_between(x,y,z,where=y>z,interpolate=True,color="#bfe7d8",label="Entangled")
a.plot(x,y,lw=2.2,color=blue,label="Empty")
a.plot(x,z,lw=2.2,color=orange,label="One stored")
a.axvline(pi*2*sqrt(2/3),color=ink,ls="--",lw=1.35)
a.set(xlabel="Second pulse area (radians)",ylabel="Second transfer probability",xlim=(0,6),ylim=(0,1.03))
a.legend(ncol=3,loc="upper center",bbox_to_anchor=(.5,-.215),frameon=False,fontsize=10)
for i, (r,label,color) in enumerate(zip(rows,["Coherent","Time recorded"],[green,gray])):
    p = [float(r[key]) for key in ("antisymmetric","symmetric","none","both")]
    xi = np.arange(4)+.375*(i-.5)
    b.bar(xi,p,width=.35,color=color,label=label)
    for h,v in zip(xi,p):
        b.text(h,v+.019,f"{v:.1%}" if v>1.e-9 else "0",color=color,ha="center",fontsize=9.4)
b.set(xticks=np.arange(4),xticklabels=["Difference","Sum","Neither","Both"],ylim=(0,1.08))
b.legend(loc="upper right",frameon=False)
for ax in (a,b):
    ax.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
    ax.grid(axis="y",color="#d1dfe6",alpha=.55)
    ax.set_axisbelow(True)
fig.text(.557,.115,"The same pulse counts can conceal different interference.",color=gray,fontsize=10.4)
fig.savefig(ROOT/"when.png",dpi=155,facecolor="white")
