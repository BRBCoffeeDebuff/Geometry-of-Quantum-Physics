"""A fixed wave tests a stationary device through a boundary distance."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,blue,orange,green,gray

style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(11.8,4.95))
fig.subplots_adjust(left=.082,right=.97,top=.75,bottom=.185,wspace=.29)
fig.suptitle("One wave can test a whole family of phase shifters",x=.034,y=.956,ha="left",weight="bold",fontsize=16.5)
r = next(x for x in read("phase-data") if x["j"]=="12")
x = np.linspace(0,1,600)
y = np.linspace(0,.09,150)
height = np.outer(np.exp(-2*np.pi*12*y),np.sin(2*np.pi*12*x))
a.pcolormesh(x,y,height,cmap="RdBu_r",vmin=-1,vmax=1,shading="auto")
a.contour(x,y,height,levels=[-.6,-.25,-.08,.08,.25,.6],linewidths=.55,colors=[blue,blue,blue,orange,orange,orange])
a.text(.5,.071,"Only harmonic 12 differs",ha="center",weight="bold")
a.text(.5,.059,"Minimum action  ≈  0.00307 units",ha="center",fontsize=10)
a.set(xlabel="Time along the edge (periods)",ylabel="Smoothing depth (periods)")
a.set_title("A    Extend the difference into a sheet",loc="left",weight="bold",pad=12)
rows = read("phase-data")
c = float(r["upper"])/float(r["r2"])**.2
p = np.geomspace(1e-7,.3,401)
b.semilogx(p,np.minimum(1,c*(-np.log1p(-p))**.2),c=blue,lw=2.4,label="Bound for any allowed signal")
for i,v in enumerate(rows):
    x0,y0 = float(v["fail"]),float(v["signal"])
    b.plot(x0,y0,"o",color=orange,ms=7,label="Targeted sign tests" if not i else None)
    if int(v["j"]) in [12,80,37]:
        b.annotate("Harmonic "+v["j"],(x0,y0),(5,-17),textcoords="offset points",fontsize=9)
b.set(xlabel="Chance the reference match fails",ylabel="Possible change in probability",ylim=(0,1.12),xlim=(1e-7,.53))
b.legend(frameon=False,loc="upper left",fontsize=9)
b.set_title("B    Bound every signal of mean energy one",loc="left",weight="bold",pad=12,fontsize=12)
fig.savefig(ROOT/"phase.png",dpi=180)
