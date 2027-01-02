"""51N. Two waves with one boundary brightness."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,green,orange,gray

style(plt)
fig,(a,b,c)=plt.subplots(1,3,figsize=(11.8,3.75),layout="constrained")
rows=read("edgeclock-angles")
v=lambda k:[float(r[k]) for r in rows]
for h,k,col in [("Lower mean","first",blue),("Reversed","second",orange)]:
    a.plot(v("real_"+k),v("imag_"+k),label=h,color=col,lw=2)
    b.plot(v("turn"),v(k),ls="-" if k=="first" else "--",lw=3 if k=="first" else 1.8,color=col)
a.set_aspect("equal")
a.scatter([0],[0],s=22,color=gray)
a.set(title="Two complex waves",xlabel="Cosine component",ylabel="Sine component",ylim=(-1.1,1.1))
a.legend(frameon=False,fontsize=8,loc="upper left")
b.set(title="One brightness pattern",xlabel="Phase in turns",ylabel="Density relative to uniform")
rows=read("edgeclock-contrast")
for k,col in [("minimum",blue),("reverse",orange)]:
    c.plot(v("contrast"),v(k),color=col,lw=2)
c.set(title="Different amounts of energy",ylabel="Mean order",xlabel="Fringe contrast")
fig.savefig(ROOT/"edgeclock.png",dpi=180)
