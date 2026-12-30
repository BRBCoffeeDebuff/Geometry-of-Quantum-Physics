"""49J. A bounded mixed effect can force unbounded conditional sensitivity."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,style,read,orange,green,blue,gray
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.35),layout="constrained")
r=read("darkturn-data")
for n,name,c in [(0,"Ideal",blue),(2.e-6,"Two per million",orange),(.0001,"One per ten thousand",green),(.01,"One percent",gray)]:
    rows=[f for f in r if float(f["noise"])==n and float(f["h"])<=.45]
    h=np.array([float(f["h"]) for f in rows])
    L=np.array([float(f["required"]) for f in rows])
    if n==0:
        a.plot(h,np.array([float(f["edge"]) for f in rows])*2*1e3,label="Add the two separate rates",color=blue,lw=2)
        a.plot(h,np.array([float(f["both"]) for f in rows])*1e3,label="Move both dials",color=orange,lw=2)
    b.loglog(h,L,color=c,label=name,lw=2.1)
a.set(xlabel="Dial change (radians)",ylabel="Three minuses per thousand launches",xlim=(0,.4),ylim=(0,7.5))
a.set_title("Both changes start at a dark setting",weight="bold",fontsize=12)
b.set(xlabel="Dial change (radians)",ylabel="Necessary speed (single-qubit units)",ylim=(.65,1000))
b.set_title("A little background cuts off the growth",weight="bold",fontsize=12)
for ax in [a,b]:ax.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"darkturn.png",dpi=180)
