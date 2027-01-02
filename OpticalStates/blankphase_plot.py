import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,style,read,blue,green,orange
style(plt)
D=read("blankphase-data")
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,4.35),layout="constrained")
for tag,c,label in [("active",blue,"Random Hamiltonians"),("many",green,"Least costly completions"),("missed",orange,"A common output missed")]:
    z=[r for r in D if r["case"]==tag and float(r["blank"])<2.1]
    a.scatter([float(r["overlap"]) for r in z],[float(r["blank"]) for r in z],s=24,color=c,alpha=.7,label=label)
x=np.linspace(.315,1,300)
a.plot(x,1/x-1,c="black",lw=1.2,ls="--",zorder=0)
a.set(xlim=(.32,1.01),ylim=(-.06,2.12),title="Vacuum output and a change of routing",xlabel="Overlap of the two power profiles",ylabel="Mean blank photons per use")
a.legend(frameon=False,fontsize=9,loc="upper right")
x=np.array([0,1])
b.bar(x-.17,[.75,.25],width=.34,color=blue,label="First input")
b.bar(x+.17,[.25,.75],width=.34,color=green,label="Quarter-turned input")
b.set(title="A quarter-turn exchanges the shares",xticks=x,xticklabels=["Left port","Right port"],ylabel="Share of the outgoing signal",ylim=(0,1.17))
b.legend(ncol=2,fontsize=9,frameon=False,loc="upper center")
b.text(.5,.965,"At least 0.1547 photons on a blank",ha="center",va="center",color=orange)
fig.savefig(ROOT/"blankphase.png",dpi=180)
