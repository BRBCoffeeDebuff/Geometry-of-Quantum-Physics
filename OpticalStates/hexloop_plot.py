"""51J. The observable loop and an explicit counterexample."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,green,orange,gray
import numpy as np

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.3),layout="constrained")
r=read("hexloop-path")
x,y=[np.array([float(v[k]) for v in r]) for k in ["X","Y"]]
for scale,col in [(1,green),(.55,orange)]:
    a.plot(scale*x,scale*y,color=col,lw=2)
    a.annotate("",xy=(scale*x[68],scale*y[68]),xytext=(scale*x[48],scale*y[48]),
               arrowprops=dict(arrowstyle="->",lw=2,color=col))
for i,lab in enumerate(["A, C","B, C","B, A","C, A","C, B","A, B"]):
    a.text(1.18*x[120*i],1.15*y[120*i],lab,ha="center",va="center",fontsize=10)
a.scatter([0],[0],color=gray,s=15)
a.set(aspect="equal",xlim=(-2.25,2.25),ylim=(-2.3,2.3),title="Opposite inputs, three possible lamps")
a.axis("off")
r=read("hexloop-noise")
b.plot([float(q["error"])*100 for q in r],[float(q["energy"]) for q in r],lw=2,color=blue)
b.axhline(1,color=gray,ls=":")
b.scatter([0,22.5],[float(r[0]["energy"]),float(r[45]["energy"])],color=[green,orange],zorder=4)
b.set(title="One winding until contrast disappears",xlabel="Wrong answers (%)",ylabel="Mean squared speed")
fig.savefig(ROOT/"hexloop.png",dpi=180)
