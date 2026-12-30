"""50S. Cost of an unknown diameter."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,blue,orange,gray
style(plt)
r=read("pulsebits-data")[:-3]
def get(k):
    return np.array([float(v[k]) for v in r])
n=get("n")
c=float(read("pulsebits-summary")[0]["crossing"])
fig,(a,b)=plt.subplots(1,2,figsize=(9.4,4),layout="constrained")
for name,color,label in [("early",gray,"Diameter known"),("optimal",blue,"Diameter revealed later"),("heterodyne",orange,"Heterodyne")]:
    a.plot(n,get(name),color=color,label=label,lw=2,ls="--" if name=="early" else "-")
a.set(ylabel="Probability of the right sign",ylim=(.48,1.018),title="One pulse, two possible questions")
a.legend(frameon=False,fontsize=9,loc="lower right")
b.plot(n,100*get("gap"),c=blue,lw=2)
b.fill_between(n,100*get("gap"),color=blue,alpha=.1)
b.axvline(c,ls=":",color=gray)
b.text(c+.045,3.7,f"Zero cost\nfrom {c:.4f}",fontsize=10,color=blue)
b.set(ylabel="Loss in percentage points",title="The cost vanishes at finite intensity")
for ax in (a,b):
    ax.set(xlim=(0,1.4),xlabel="Mean photons in the received mode")
    ax.title.set_fontsize(11.8)
    ax.title.set_fontweight("bold")
fig.savefig(ROOT/"pulsebits.png",dpi=180)
