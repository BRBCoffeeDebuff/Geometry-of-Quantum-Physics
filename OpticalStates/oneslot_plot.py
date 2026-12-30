"""50O. Two recipes whose invisible correlations cannot agree."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,blue,orange,gray
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(9.6,4.35),layout="constrained",gridspec_kw=dict(width_ratios=[.9,1.4]))
t=np.linspace(0,2*np.pi,512)
a.plot(np.cos(t),np.sin(t),c=gray,lw=1)
a.plot([-1,1],[0,0],c=orange,lw=2,marker="o")
a.plot([0,0],[-1,1],c=blue,lw=2,marker="o")
for x,y,label in [(1.16,0,"+Z"),(-1.16,0,"−Z"),(0,1.15,"+X"),(0,-1.15,"−X")]:
    a.text(x,y,label,ha="center",va="center",fontsize=10)
a.scatter([0],[0],s=50,c="white",edgecolors="black",zorder=5)
a.set(xlim=(-1.34,1.34),ylim=(-1.34,1.34))
a.set_aspect("equal");a.set_axis_off()
a.set_title("Same input mixture",weight="bold",fontsize=12)
r=read("oneslot-mixtures")[1]
for j,key,c in [(0,"Z",orange),(1,"other_",blue)]:
    x,y=float(r[key+"lo"]),float(r[key+"hi"])
    b.plot([x,y],[j,j],lw=5,color=c,solid_capstyle="round")
    b.text((x+y)/2,j+.13,f"{x:.3f} to {y:.3f}",color=c,ha="center",fontsize=10)
b.axvspan(float(r["Zhi"]),float(r["other_lo"]),color=gray,alpha=.08)
b.text(.06,.5,"Gap\n0.216",ha="center",va="center",color=gray,weight="bold")
b.set(xlim=(-.37,.365),ylim=(-.35,1.42),yticks=[0,1],yticklabels=["Z pair","X pair"],xlabel="Possible mean correlation on the hidden axis")
b.set_title("Incompatible output mixtures",weight="bold",fontsize=12)
fig.savefig(ROOT/"oneslot.png",dpi=180)
