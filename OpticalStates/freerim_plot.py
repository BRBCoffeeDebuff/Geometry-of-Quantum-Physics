"""44S. Harmonic continuation of the grid solution, and the measured fringe."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,blue,orange,gray,green,ink,ROOT
from freerim import grid

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.4,4.7),gridspec_kw={"width_ratios":[.87,1.25]})
n=768
t=2*np.pi*np.arange(n+1)/n
r=np.linspace(0,1,160)
x=grid(n,np.pi/12)[0]
y=np.fft.irfft(np.fft.rfft(x)[None,:]*r[:,None]**np.arange(n//2+1),axis=1)
z=np.c_[y,y[:,0]]
u=r[:,None]*np.cos(t)
v=r[:,None]*np.sin(t)
a.contourf(u,v,z,np.linspace(-1,1,51),cmap="RdBu_r")
a.contour(u,v,z,[-.8,-.6,-.4,-.2,0,.2,.4,.6,.8],colors="white",linewidths=.78,alpha=.85,linestyles="solid")
a.plot(np.cos(t),np.sin(t),color=ink,lw=.85)
for j in [0,np.pi]:
    ang=np.linspace(-np.pi/12,np.pi/12,100)+j
    a.plot(np.cos(ang),np.sin(ang),color=green,lw=6,solid_capstyle="round")
a.text(0,-1.18,"Green arcs fix the response",ha="center",color=green,fontsize=10)
a.text(-1.08,0,"−1",ha="right",va="center",weight="bold")
a.text(1.08,0,"+1",ha="left",va="center",weight="bold")
a.set(aspect="equal",xlim=(-1.31,1.31),ylim=(-1.23,1.12))
a.set_axis_off()
a.set_title("The lowest-energy filling",fontsize=12,weight="bold")
rows=read("freerim-data")
d=[float(q["deg"]) for q in rows]
for lo in [0,165]:
    b.axvspan(lo,lo+15,color=green,alpha=.12)
for key,c,title in [("qubit",blue,"Qubit or wave intensity"),("disk",orange,"Free rim, 15° calibrated")]:
    p=np.array([float(q[key]) for q in rows])
    b.plot(d,p,color=c,lw=2.4,label=title)
    b.scatter([60],[p[240]],color=c,zorder=3)
    b.text(64 if key=="qubit" else 56,p[240]+(.018 if key=="qubit" else -.07),
           f"{100*p[240]:.1f}%",ha="left" if key=="qubit" else "right",color=c,fontsize=10,weight="bold")
b.set(xlim=(0,180),ylim=(-.035,1.055),xticks=np.arange(0,181,30),xlabel="Phase difference (degrees)",ylabel="Yes probability")
b.set_title("What happens between the two arcs?",fontsize=12,weight="bold",loc="left")
b.legend(frameon=False,fontsize=9,loc="upper right")
b.grid(alpha=.13)
fig.tight_layout(pad=1.4,w_pad=1.4)
fig.savefig(ROOT/"freerim.png",dpi=180)
