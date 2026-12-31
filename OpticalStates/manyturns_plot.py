"""49K. The cost of matching one set of instructions across scales."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,style,read,orange,green,blue,gray
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.2,4.3),layout="constrained",width_ratios=[1.25,1])
r=read("manyturns-data")
n=[int(x["n"]) for x in r]
for label,key,c in [("One step at a time","one",gray),("Necessary for one shared law","multiple",blue),
                    ("One explicit law","attained",orange)]:
    a.plot(n,[float(x[key]) for x in r],lw=2,color=c,marker="o",ms=4,label=label)
a.set_xscale("log",base=2)
a.set(xlabel="Number of successive halvings, including the first step",
      ylabel="Root change divided by √step",ylim=(0,1.5),xticks=n,xticklabels=n)
a.legend(frameon=False,fontsize=9)
a.set_title("Why a common law costs more",fontsize=12,weight="bold")
r=read("manyturns-check")
e=1.e6*np.array([float(x["error"]) for x in r]).reshape(4,4)
b.imshow(e,cmap="Blues",vmin=-6,vmax=105)
for (i,j),v in np.ndenumerate(e):
    b.text(j,i,f"{abs(v):.1f}",ha="center",va="center",color="white" if v>58 else gray)
vals=[100,50,25,12.5]
b.set(xticks=range(4),yticks=range(4),xticklabels=vals,yticklabels=vals,
      xlabel="Second dial step (mrad)",ylabel="First dial step (mrad)")
b.set_title("Excess triples per million launches",fontsize=12,weight="bold")
fig.savefig(ROOT/"manyturns.png",dpi=180)
