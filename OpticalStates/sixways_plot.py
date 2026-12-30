"""A hexagon, two invisible differences and the largest observable fringe."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import style,ROOT,blue,orange,gray,green,read
style(plt)
fig,(a,b,c)=plt.subplots(1,3,figsize=(13.8,4.7),width_ratios=[.86,1.12,1.14],layout="constrained")
t=np.linspace(0,2*np.pi,361)
a.plot(np.cos(t),np.sin(t),color=gray,lw=1)
for h,clr,label in [(1,blue,"First triple"),(-1,orange,"Second triple")]:
    r=np.arange(4)*2*np.pi/3
    a.plot(h*np.cos(r),h*np.sin(r),color=clr,marker="o",label=label,zorder=4)
for ph in (0,2*np.pi/3,4*np.pi/3):
    a.plot([-np.cos(ph),np.cos(ph)],[-np.sin(ph),np.sin(ph)],color=gray,ls="--",lw=1)
a.scatter(0,0,color=green,s=45,zorder=5)
a.set_aspect("equal")
a.set_axis_off()
a.legend(loc="upper center",bbox_to_anchor=(.5,-.015),fontsize=10,ncol=2,columnspacing=.7,handlelength=1.1)
a.set_title("Five ways to reach the center",weight="bold",fontsize=12,pad=12)
rows=read("sixways-surface")
D=np.array([float(x["limit"]) for x in rows]).reshape(51,51)
tx=np.linspace(0,1,51)
b.plot(tx,D[0],color=blue,lw=2.7,label="Opposite mixtures agree")
b.axhline(.65,color=orange,ls="--",label="Target contrast")
r=read("sixways-test")[0]
x=float(r["trine_required"])
b.plot([x,x],[.56,.65],color=orange,ls=":")
b.scatter([x],[.65],color=orange,zorder=4)
b.text(x+.025,.575,".271",color=orange)
b.set(xlim=(0,.55),ylim=(.56,.68),xlabel="Allowed difference between triples",ylabel="Largest contrast")
b.set_title("One difference allowed",weight="bold",fontsize=12,pad=12)
b.legend(fontsize=9,loc="lower right",bbox_to_anchor=(1,.25))
b.grid(axis="y",alpha=.12)
cs=c.contourf(tx,tx,D.T,levels=np.linspace(.57,1.,18),cmap="viridis")
z=c.contour(tx,tx,D.T,levels=[.65,.80,.90,.97],colors="white",linewidths=1.2)
c.clabel(z,inline=True,fmt="%.2f",fontsize=9)
c.set(xlabel="Mean difference among opposite mixtures",ylabel="Difference between triples")
c.set_title("Largest contrast with both",weight="bold",fontsize=12,pad=12)
fig.savefig(ROOT/"sixways.png",dpi=180)
