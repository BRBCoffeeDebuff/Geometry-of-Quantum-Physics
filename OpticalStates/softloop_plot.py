"""51K. What a small mean error implies about speed."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,green,orange,gray

style(plt)
z=read("softloop-data")
fig,(a,b)=plt.subplots(1,2,figsize=(11,4),layout="constrained")
for k,c,label in [("worst_bound",blue,"Error cap at every axis"),("mean_bound",green,"Mean error, full bound"),
                  ("weak",orange,"Mean error, weaker bound")]:
    a.semilogx([float(q["mean"]) for q in z],[float(q[k]) for q in z],color=c,label=label,lw=2)
a.axhline(1,color=gray,ls=":")
a.set(title="What remains of the three-lamp cost?",xlabel="Maximum or mean wrong fraction",ylabel="Required mean squared speed")
a.legend(frameon=False,fontsize=9)
z=read("softloop-narrow")
for k,c,label in [("mean",blue,"Mean error"),("peak",orange,"Largest error")]:
    b.semilogx([float(q["width"]) for q in z],[100*float(q[k]) for q in z],"o-",label=label,color=c)
b.set(title="A narrow error can hide in a mean",xlabel="Width of disturbance (radians)",ylabel="Wrong answers (%)")
b.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"softloop.png",dpi=180)
