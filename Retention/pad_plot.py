"""What an independently calibrated response buys and how it can fail."""
from pad import ROOT, B, INPUT, NULL, lower
import csv
import matplotlib.pyplot as plt
import numpy as np


def table(name):
    with (ROOT/("pad-"+name+".csv")).open() as f:
        return list(csv.DictReader(f))


ink,blue,orange,gray,green="#12394c","#355f99","#b74416","#546d7a","#067363"
plt.rcParams.update({"font.size":11,"axes.spines.top":False,"axes.spines.right":False,
                     "text.color":ink,"axes.labelcolor":ink,"xtick.color":ink,"ytick.color":ink,
                     "axes.edgecolor":ink})
fig,(a,b)=plt.subplots(1,2,figsize=(11.4,5.35))
fig.subplots_adjust(left=.077,right=.968,top=.735,bottom=.21,wspace=.34)
r = np.linspace(.38,1,1000)
coh = np.maximum(0.,np.array([lower(x,B) for x in r])+INPUT-1.)
diag = np.maximum(0.,(r-B)/(1-B)+INPUT-1.)
a.plot(r,diag,color=blue,lw=2,label="Energy-diagonal meter")
a.plot(r,coh,color=green,lw=2,label="Coherence allowed")
a.axvline(NULL,lw=1,color=gray,ls="--")
for name,c in (("joint",green),("joint_diagonal",blue)):
    v = float(table("bounds")[2][name])
    a.plot(NULL,v,"o",c=c)
    if name=="joint":
        a.text(NULL+.006,v-.032,f"{v:.1%}",ha="left",va="top",color=c,weight="bold")
    else:
        a.text(NULL-.021,v+.005,f"{v:.1%}",ha="right",va="bottom",color=c,weight="bold")
a.set(xlim=(.38,1),ylim=(-.02,.68),xticks=[.4,.5,.6,.7,.8,.87,1],
      ylabel="Lower bound on joint probability",xlabel="Fraction passing the meter test")
a.set_title("One energy unit and at least 0.90 in the pad",loc="left",size=11.4,pad=14,weight="bold")
a.legend(loc="upper left",frameon=False,fontsize=10)
bars = table("impostors")
xs = np.arange(3)
for j,(k,label,c) in enumerate((("paid","Real pad",green),("hidden","Hidden output",orange),("work","Power input",blue))):
    b.bar(xs+(j-1)*.225,[float(row[k]) for row in bars],.21,color=c,label=label)
b.axhline(.9405,ls=":",lw=1,c=gray)
b.set(xticks=xs,xticklabels=("Calibrated\npad","Extra channel\nin reading","Powered\npad"),
      ylim=(0,1.34),yticks=[0,.25,.5,.75,1],ylabel="Mean energy per launch in reference units")
b.set_title("Identical readings can hide different transfers",loc="left",size=11.4,pad=14,weight="bold")
b.legend(ncols=2,loc="upper left",fontsize=9.8,columnspacing=1.1,frameon=False)
for ax in (a,b):
    ax.set_axisbelow(True)
    ax.grid(axis="y",alpha=.17)
fig.text(.042,.91,"How much energy stayed at the marked site?",weight="bold",size=16.5)
fig.text(.042,.828,"Left, bounds with a trusted meter and an isolated receiver. Right, what happens if either assumption fails.",color=gray)
fig.text(.042,.034,"Conditional calculation with a switched input test. Energy conservation includes every output and any external supply.",size=10,color=gray)
fig.savefig(ROOT/"pad.png",dpi=180)
