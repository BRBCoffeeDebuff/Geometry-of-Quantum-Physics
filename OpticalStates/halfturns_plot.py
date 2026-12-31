"""44D. How midpoint comparisons bound a held-out probability."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,ink,blue,orange,gray,green,ROOT
style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(10.9,4.5),gridspec_kw={"width_ratios":[1,1.22]})
th = np.arccos(.4)
t = np.array([0,th/2,th,(th+np.pi)/2,np.pi])
u = np.linspace(0,np.pi,501)
a.plot(np.cos(u),np.sin(u),color=gray,alpha=.3)
for i in range(4):
    c = blue if i<2 else green
    q = np.linspace(t[i],t[i+1],100)
    a.plot(np.cos(q),np.sin(q),lw=3,c=c)
    mid = np.mean(t[i:i+2])
    a.text(.64*np.cos(mid),.64*np.sin(mid),"33.2°" if i<2 else "56.8°",
           color=c,fontsize=9,ha="center",va="center")
a.plot([1,.4],[0,np.sin(th)],ls="--",color=orange,lw=1.7)
a.scatter(np.cos(t),np.sin(t),s=55,color=[ink,blue,orange,green,ink],zorder=4)
a.text(.4,1.08,"Target",ha="center",color=orange,fontweight="bold")
a.text(-1.,-.16,"Opposite",ha="center",fontsize=10)
a.text(1.,-.16,"Start",ha="center",fontsize=10)
a.text(0,.21,"70% match",color=orange,fontweight="bold",ha="center")
a.set_xlim(-1.34,1.29)
a.set_ylim(-.4,1.4)
a.set_aspect("equal")
a.axis("off")
a.set_title("Skip the direct comparison",fontweight="bold",pad=10,loc="left")
rows = [s for s in read("halfturns-data") if float(s["x"])==.4]
for y,i,label in [(4,0,"Qubit"),(3,2,"Twist"),(2,3,"Plateau"),(1,1,"Parity"),(0,5,"Bump")]:
    d = rows[i]
    l,h,p = [100*float(d[k]) for k in ("low","high","target")]
    b.plot([l,h],[y,y],lw=4,c=blue,solid_capstyle="round")
    b.scatter([l,h],[y,y],marker="|",s=100,c=blue,zorder=3)
    b.scatter([p],[y],s=56,c=orange if i==5 else green,edgecolor="white",zorder=5)
b.set_xlim(19,101)
b.set_xlabel("Target match rate (%)")
b.set_yticks(range(5),["Bump","Parity","Plateau","Twist","Qubit"])
b.set_ylim(-.5,5.25)
b.set_title("Check the unmeasured rate",fontweight="bold",pad=10,loc="left")
b.plot([23,31],[4.8,4.8],color=blue,lw=4)
b.text(34,4.8,"Allowed",va="center",fontsize=9)
b.scatter([56],[4.8],c=green,s=40)
b.text(59,4.8,"Inside",va="center",fontsize=9)
b.scatter([76],[4.8],c=orange,s=40)
b.text(79,4.8,"Outside",va="center",fontsize=9)
b.grid(axis="x",alpha=.15)
fig.tight_layout(w_pad=1.7)
fig.savefig(ROOT/"halfturns.png",dpi=180)
