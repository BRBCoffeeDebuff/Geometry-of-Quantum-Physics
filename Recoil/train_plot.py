"""28E. The two-register test and a fixed three-register readout."""
import csv
import numpy as np
from matplotlib import pyplot as plt
from check import ROOT
ink, blue, orange, gray, green = "#12394c", "#355f99", "#b74416", "#546d7a", "#067363"
plt.rcParams.update({"font.size":11, "axes.spines.top":False, "axes.spines.right":False,
                     "text.color":ink, "xtick.color":ink, "ytick.color":ink,
                     "axes.labelcolor":ink, "axes.edgecolor":ink})
def load(name):
    with (ROOT/("train-"+name+".csv")).open() as f:
        return list(csv.DictReader(f))
p = load("data")[0]
rows = load("fixed")[:4]
fig = plt.figure(figsize=(13.6,6.2))
fig.text(.07,.896,"Each pair is separable. The complete state is entangled.",fontsize=20,weight="bold")
fig.text(.07,.819,"Three sources meet two initially empty receivers in sequence. Store each source together with its output.",fontsize=12.4,color=gray)
gs = fig.add_gridspec(1,2,left=.074,right=.965,wspace=.46,top=.65,bottom=.217,width_ratios=(.9,1.13))
a,b = [fig.add_subplot(gs[i]) for i in range(2)]
a.set_title("Take just two launches",loc="left",fontsize=13,pad=18,weight="bold")
b.set_title("Read all three with one fixed instrument",loc="left",fontsize=13,pad=18,weight="bold")
for y,pair in enumerate(("12","13","23")):
    val = float(p["margin"+pair])
    a.barh(2-y,val,color=green,height=.54)
    a.text(val+.004,2-y,f"{val:.4f}",ha="left",va="center",color=green,fontsize=11)
a.set(yticks=[2,1,0],yticklabels=["1 + 2","1 + 3","2 + 3"],xlabel="Pair margin   •   positive means separable here",
      xlim=(0,.163),xticks=[0,.05,.1,.15])
for y,r in enumerate(rows):
    val = float(r["ideal"])
    color = orange if val>0 else gray
    b.barh(3-y,val,color=color,height=.54)
    b.text(val+np.sign(val)*.016,3-y,f"{val:+.3f}",ha="left" if val>0 else "right",va="center",color=color,fontsize=11)
b.axvline(0,color=ink,lw=1.)
b.set(yticks=[3,2,1,0],yticklabels=["Chosen pulses","Equal pulses","Times recorded","Third pulse off"],
      xlabel="Witness score   •   positive rules out full separability",xlim=(-.55,.457),xticks=[-.4,-.2,0,.2,.4])
for ax in (a,b):
    ax.grid(axis="x",color="#d1dfe6",alpha=.55)
    ax.set_axisbelow(True)
fig.text(.07,.063,"Calculated for an ideal device. A negative score is inconclusive. The equal pulses need a different instrument to expose their entanglement.",color=gray,fontsize=10.4)
fig.savefig(ROOT/"train.png",dpi=155,facecolor="white")
