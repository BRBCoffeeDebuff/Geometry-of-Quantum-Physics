"""Turning the passive clock toward disjoint output patterns."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,style,blue,orange,gray,green,ROOT
style(plt)
rows=read("pairturn-data")
fig,(ax,bx)=plt.subplots(1,2,figsize=(10.7,3.75),layout="constrained")
for target,color in [("whole",blue),("split",orange)]:
    v=[r for r in rows if r["target"]==target and 0<=float(r["fraction"])<=1]
    x=[float(r["length"]) for r in v]
    ax.plot(x,[100*float(r["success"]) for r in v],color=color,lw=2,label="Correct "+target+" pattern")
    bx.plot(x,[100*float(r["split"]) for r in v],color=color,lw=2,label="Aim for "+target)
ax.plot(x,[100*float(r["worst"]) for r in v],ls=":",c=gray,lw=2,label="Target rate for worst input")
ax.set(title="Both routes reach the same score",ylabel="Launches (%)",ylim=(20,103))
bx.set(title="Only one route keeps the pair together",ylabel="Two different exits (%)",ylim=(-3,103))
for a in [ax,bx]:
    a.set(xlabel="Extra rotation (radians)",xlim=(0,1),xticks=[0,.25,.5,.75,.955])
    a.legend(frameon=False,fontsize=9,loc="upper left")
fig.savefig(ROOT/"pairturn.png",dpi=180)
