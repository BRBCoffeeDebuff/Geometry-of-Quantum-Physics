import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import style,blue,orange,green,gray,ROOT,read

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.9,4.3),layout="constrained")
z=np.arange(13)*np.pi/6
t=np.linspace(0,2*np.pi,400)
a.plot(np.cos(t),np.sin(t),color=blue,label="Allowed disk")
a.plot(np.cos(z),np.sin(z),color=orange,marker="o",ms=4,label="Allowed polygon")
p=np.pi/12
a.plot([0,1],[0,np.tan(p)],color=green,lw=2.3,label="A longer reader arrow")
a.set_aspect("equal")
a.axis("off")
a.set(title="Same twelve points, different allowed states")
a.legend(frameon=False,loc="lower center",ncol=1,fontsize=9,bbox_to_anchor=(.5,.13))
r=read("fringeplane-polygon")
for col,c,l in [("ball",blue,"Disk"),("tilted",orange,"Polygon, same score"),("amplified",green,"Polygon, higher score")]:
    b.plot(range(12),[float(q[col]) for q in r],color=c,label=l,lw=2 if col!="amplified" else 1.3,marker="o" if col!="amplified" else "x",ls="--" if col=="amplified" else "-")
b.set(title="One number can miss a changed fringe",xlabel="Total setting modulo 12",ylabel="Mean signed report",xticks=range(12),ylim=(-1.12,1.42))
b.legend(loc="upper center",ncol=3,frameon=False,fontsize=8.6)
fig.savefig(ROOT/"fringeplane.png",dpi=180)
