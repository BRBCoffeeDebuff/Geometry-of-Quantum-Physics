"""51B. Saturating the number of possible zeros."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,green,orange,gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,4),layout="constrained")
z=[r for r in read("edgezero-data") if r["case"]=="equal" and r["k"]=="2" and float(r["h"])>0]
for j,col,label in [("lower",orange,"Guaranteed error floor"),("achieved",green,"One joint strategy"),("upper",gray,"Overlap ceiling on error")]:
    a.loglog([float(r["h"]) for r in z],[float(r[j]) for r in z],"o-",label=label,color=col)
a.set(title="Two photons, four equally spaced lines",xlabel="Phase imbalance",ylabel="Probability of wrong sign")
a.legend(frameon=False,fontsize=9)
z=read("edgezero-near")
b.loglog([float(r["epsilon"]) for r in z],[float(r["lower"]) for r in z],color=blue,lw=2)
b.set(title="Two questions nearly coincide",xlabel="Angle separating the first two lines (rad)",ylabel="Error floor at imbalance 0.6")
fig.savefig(ROOT/"edgezero.png",dpi=180)
