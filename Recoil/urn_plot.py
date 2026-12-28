"""28C. Distinguish prediction of a record from preparation of a definite share."""
import csv
import numpy as np
from matplotlib import pyplot as plt
from matplotlib.ticker import PercentFormatter
from check import ROOT

ink, blue, orange, gray, green = "#12394c", "#355f99", "#b74416", "#546d7a", "#067363"
plt.rcParams.update({"font.size":11, "axes.spines.top":False, "axes.spines.right":False,
                     "text.color":ink, "xtick.color":ink, "ytick.color":ink,
                     "axes.labelcolor":ink, "axes.edgecolor":ink})
with (ROOT/"urn-data.csv").open() as f:
    rows = list(csv.DictReader(f))
fig = plt.figure(figsize=(13.4,6.2))
fig.text(.066,.90,"One random direction predicts a whole sequence", fontsize=20,weight="bold")
fig.text(.066,.825,"Begin with two empty oscillators. Keep the stored excitations between launches.", fontsize=12.5,color=gray)
gs = fig.add_gridspec(1,2,left=.07,right=.965,wspace=.32,top=.675,bottom=.245)
a,b = [fig.add_subplot(gs[i]) for i in range(2)]
a.set_title("What a run of left labels tells us", loc="left", weight="bold", fontsize=13,pad=13)
b.set_title("Two pulses, every launch counted", loc="left", weight="bold", fontsize=13,pad=13)
x = np.linspace(0,1,201)
for j,color,name in ((0,gray,"Before the run"),(1,blue,"One left"),(3,orange,"Three left")):
    a.plot(x,(j+1)*x**j,color=color,lw=2.4,label=name)
a.legend(frameon=False,loc="upper left")
a.set(xlabel="Inferred left share",ylabel="Probability density",ylim=(0,4.1),xlim=(0,1))
for j,(key,color,label) in enumerate((("primary",green,"Same basis"),("cross",blue,"Rotated basis"))):
    p = np.zeros(3)
    for row in rows:
        if row["case"]!=key:
            continue
        y = row["record"]
        p[2 if "0" in y else int(y[0]!=y[1])]+=float(row["direct"])
    pos = np.arange(3)+(j-.5)*.38
    b.bar(pos,p,width=.35,color=color,label=label)
    for xi,yi in zip(pos,p):
        b.text(xi,yi+.014,f"{yi:.1%}",ha="center",fontsize=10,color=color)
b.set(xticks=[0,1,2],xticklabels=["Same labels","Opposite labels","Any center"],ylim=(0,.75))
b.legend(frameon=False,loc="upper right")
b.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
for ax in (a,b):
    ax.grid(axis="y",color="#d1dfe6",alpha=.55)
    ax.set_axisbelow(True)
fig.text(.067,.075,"Left   The share summarizes evidence from successful transfers.      Right   Only the second analyzer changes. Results are calculated.", color=gray,fontsize=10.5)
fig.savefig(ROOT/"urn.png",dpi=155,facecolor="white")
