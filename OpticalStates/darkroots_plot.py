"""49O. Roots and a false continuation off the physical circle."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,style,read,orange,green,blue,gray
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(10.8,4.25),layout="constrained",width_ratios=[1,1.4])
t=np.linspace(0,2*np.pi,500)
a.plot(np.cos(t),np.sin(t),color=gray,lw=1.4)
a.plot([-1.2,1.25],[0,0],lw=.7,color=gray)
a.plot([0,0],[-1.15,1.15],lw=.7,color=gray)
for phi in [0,60,-60]:
    x,y=np.cos(np.deg2rad(phi)),np.sin(np.deg2rad(phi))
    a.plot([0,x],[0,y],color=blue,lw=2)
    a.scatter([x],[y],color=orange,zorder=3,s=60)
    a.text(x*1.2,y*1.2,f"{phi}°",fontsize=10,ha="center",va="center")
a.set_aspect("equal")
a.axis("off")
a.set_title("The only three roots",fontsize=12,weight="bold")
h=np.linspace(0,.5,251)
s=np.arctan(h)
b.axhline(0,color=gray,lw=.8)
b.plot(h,1e3*(np.sqrt(3)*np.sin(s)+1-np.cos(s))**2/128,color=blue,lw=2.4,label="Turn on the circle")
b.plot(h,-1e3*h*h/64,color=orange,ls="--",lw=2.4,label="Continue along the tangent")
r=read("darkroots-tangent")[:5]
b.scatter([float(x["h"]) for x in r],[float(x["formal"])*1e3 for x in r],color=orange,zorder=3)
b.set(xlabel="Tangent displacement",ylabel="Three-minus probability × 1,000")
b.legend(frameon=False,loc="upper left",fontsize=9)
b.set_title("Why outer vertices fail",fontsize=12,weight="bold")
fig.savefig(ROOT/"darkroots.png",dpi=180)
