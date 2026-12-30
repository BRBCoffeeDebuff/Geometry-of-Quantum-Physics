"""50P. An exact test per crossing, with a search over all crossings."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,blue,orange,gray
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(9.8,4.25),layout="constrained",gridspec_kw=dict(width_ratios=[.8,1.35]))
r=read("crossing-data")
t=np.linspace(0,2*np.pi,501)
a.plot(np.cos(t),np.sin(t),c=gray,lw=1)
x=np.cos(14*np.pi/24);y=np.sin(14*np.pi/24)
for xs,ys,c in [([-1,1],[0,0],blue),([x,x],[-y,y],orange)]:
    a.plot(xs,ys,c=c,lw=2,marker="o")
a.scatter([x],[0],s=60,c="white",edgecolors="black",zorder=4)
a.set(xlim=(-1.12,1.12),ylim=(-1.12,1.12));a.set_aspect("equal");a.set_axis_off()
a.set_title("A crossing off center",weight="bold",fontsize=12)
for i,label,c in [(0,"Start at 0°",blue),(1,"Shift by 0.37 step",orange)]:
    k=r[i::2]
    b.plot([int(v["n"]) for v in k],[float(v["half_gap"]) for v in k],marker="o",c=c,lw=1.8,label=label)
b.set(xlabel="Number of evenly spaced phases",ylabel="Required interval enlargement",ylim=(-.005,.128))
b.set_title("A small grid can miss the contradiction",weight="bold",fontsize=12)
b.legend(frameon=False,fontsize=9,loc="lower right")
fig.savefig(ROOT/"crossing.png",dpi=180)
