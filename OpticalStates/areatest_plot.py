"""50U. Design power, not data."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.stats import binom
import numpy as np
from common import ROOT,read,style,blue,green,orange,gray

style(plt)
r=read("areatest-data")
n,k=int(r[0]["N"]),int(r[0]["k"])
fig,(a,b)=plt.subplots(1,2,figsize=(11,3.9),layout="constrained")
x=np.arange(k-500,k+850)
for row,c,label in zip(r,[orange,blue,green],["Null ceiling","Lower forecast","Nominal"]):
    a.plot(x,binom.pmf(x,n,float(row["success"])),label=label,color=c,lw=2)
a.axvline(k,color=gray,ls="--",label=f"Reject at {k:,}")
a.set(title="40,000 recorded trials",xlabel="Correct signs, including all launches",ylabel="Probability per count")
a.legend(frameon=False,fontsize=9)
q=read("areatest-eff")
b.plot([100*float(z["eff"]) for z in q],[float(z["power"]) for z in q],color=blue,lw=2)
b.axhline(.9,color=gray,ls=":")
b.axvline(94,color=gray,ls="--")
b.set(title="How much loss can the receiver afford?",xlabel="Through efficiency (%)",ylabel="Guaranteed power under model",ylim=(-.03,1.03))
fig.savefig(ROOT/"areatest.png",dpi=180)
