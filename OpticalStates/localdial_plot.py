"""The cost of missing a zero in the three-output table."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import ROOT,style,read,blue,orange,green,gray
from localdial import kernel
style(plt)
fig,(a,b,c)=plt.subplots(1,3,figsize=(14.7,4.7),layout="constrained")
grid=read("localdial-grid")
for outer,color,label in [(0,blue,"Physical directions"),(1,orange,"Outer vertices")]:
    p=[v for v in grid if int(v["outer"])==outer and not float(v["offset"])]
    a.plot([int(v["axes"]) for v in p],[float(v["threshold_factor"]) for v in p],"o-",
           color=color,label=label,lw=2)
a.axhline(1,color=gray,ls="--",lw=1.1)
a.set(xlabel="Axes per receiver",ylabel="Largest multiplier on correlations",ylim=(.53,1.13))
a.legend(loc="lower right",frameon=False,fontsize=9)
a.set_title("Two finite calculations",weight="bold",fontsize=12)
h=np.linspace(-.28,.28,161)
z=1000*np.array([[kernel(u,v) for u in h] for v in h])
im=b.contourf(h,h,z,levels=16,cmap="Blues")
cc=b.contour(h,h,z,levels=[.1,.5,1,2,3],colors=gray,linewidths=.95)
b.clabel(cc,fmt="%g",fontsize=9)
b.scatter(0,0,s=40,color=orange)
b.set(xlabel="First offset (radians)",ylabel="Second offset (radians)")
b.set_title("All minus per 1,000 launches",weight="bold",fontsize=12)
curve=read("localdial-zero")
for white,col,label in [(0,blue,"Zero background"),(1.e-6,green,"One in a million"),(.0001,orange,"One in ten thousand")]:
    p=[x for x in curve if float(x["white"])==white]
    c.loglog([float(x["step"]) for x in p],[float(x["ratio"]) for x in p],color=col,label=label,lw=2.3)
c.legend(loc="upper right",fontsize=9,frameon=False)
c.set(xlabel="Distance from the zero (radians)",ylabel="Absolute slope / probability",ylim=(.05,30000))
c.set_title("Background removes the divergence",weight="bold",fontsize=12)
fig.savefig(ROOT/"localdial.png",dpi=180)
