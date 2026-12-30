"""50V. Both the signal and the reference are charged."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,blue,green,orange,gray
from pulsebits import early

style(plt)
z=read("paidref-equal")
n=np.array([float(a["n"]) for a in z])
def col(k):
    return np.array([float(a[k]) for a in z])

fig,(a,b)=plt.subplots(1,2,figsize=(11,3.9),layout="constrained")
a.plot(n,col("early"),color=blue,label="Balanced, or asked early",lw=2)
a.plot(n,col("late"),color=orange,label="One path, asked late",lw=2)
a.set(title="Equal light for signal and reference",xlabel="Mean photons in the signal",ylabel="Probability of correct sign")
a.legend(frameon=False,fontsize=9)
b.plot(n,100*col("one"),color=orange,label="Equal reference budget",lw=2)
b.plot(n,100*(np.array([early(x) for x in n])-col("external")),ls="--",color=green,label="Ideal external reference",lw=2)
b.axvline(.7538593,color=gray,ls=":")
b.set(title="Penalty for asking late in one path",xlabel="Mean photons in the signal",ylabel="Percentage points")
b.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"paidref.png",dpi=180)
