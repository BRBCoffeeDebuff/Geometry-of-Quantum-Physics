"""51I. Which ports can support a direction, and at what speed?"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,green,orange,gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,4),layout="constrained")
z=read("raydial-ports")
for i,(lab,col) in enumerate(zip(["Right","Up","Left","Down"],[blue,green,orange,gray])):
    a.plot([float(v["turn"]) for v in z],[float(v["p"+str(i)]) for v in z],label=lab,color=col,lw=2)
a.set(title="Opposite arrows share no lit ports",xlabel="Fraction of a turn",ylabel="Port probability")
a.legend(frameon=False,ncol=4,loc="upper center",bbox_to_anchor=(.5,-.17),fontsize=9)
z=read("raydial-smooth")
for m,col in [(3,orange),(4,green)]:
    q=[r for r in z if int(r["m"])==m]
    b.plot([float(v["epsilon"]) for v in q],[float(v["energy"]) for v in q],"o-",label=f"{m} ports",color=col)
b.axhline(1,color=gray,ls=":")
b.set(title="The cost of rounding the corners",xlabel="Smoothing parameter",ylabel="Mean squared projective speed")
b.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"raydial.png",dpi=180)
