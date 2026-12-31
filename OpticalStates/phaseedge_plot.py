"""43Q. How the clock changes a shortest loop's meter readings."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,style,ink,blue,orange,gray,green,ROOT
style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(10,4.1))
data = read("phaseedge-warp")
for name,c,k in [("Original reference",blue,"original"),("Constant connection",orange,"constant")]:
    a.plot([float(r["a"]) for r in data],[100*float(r[k]) for r in data],label=name,color=c,lw=2.5)
a.set_xlabel("Clock distortion")
a.set_ylabel("Outside two shifts (%)")
a.set_xlim(0,.9)
a.axvline(.6,color=gray,ls=":",lw=1)
a.set_title("The same shortest loop",color=ink,loc="left",pad=12,weight="bold")
a.legend(frameon=False,loc="upper left",fontsize=10)
x = np.arange(3)
for j,(tag,c,label) in enumerate([("uniform",blue,"Uniform"),("warp",orange,"Retimed")]):
    row = next(r for r in read("phaseedge-speed") if r["mode"]==tag and r["n"]=="1024")
    y = [100*float(row[k]) for k in ["p0","p1","off_01"]]
    bars = b.bar(x+(j-.5)*.34,y,.33,color=c,label=label)
    b.bar_label(bars,labels=[f"{v:.1f}" for v in y],padding=2,fontsize=10)
b.set_xticks(x,["Zero","One","All other shifts"])
b.set_title("A 70/30 pulse after retiming",color=ink,loc="left",pad=12,weight="bold")
b.set_ylabel("Probability (%)")
b.set_ylim(0,94)
b.legend(frameon=False,fontsize=10)
for ax in (a,b):
    ax.set_axisbelow(True)
    ax.grid(axis="y",alpha=.16)
fig.tight_layout(w_pad=2.6)
fig.savefig(ROOT/"phaseedge.png",dpi=180)
