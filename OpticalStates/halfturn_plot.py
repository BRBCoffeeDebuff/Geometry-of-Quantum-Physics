"""51Y. Two pairs of directions sharing one symbol."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,blue,green,orange,gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.4,4.1),layout="constrained")
phi=float(read("halfturn-data")[0]["angle"])
t=np.linspace(0,2*np.pi,200)
a.plot(np.cos(t),np.sin(t),color=gray,lw=.9)
for d,col in [(phi,orange),(-phi,blue)]:
    a.plot([1,np.cos(d)],[0,np.sin(d)],"o-",lw=2,color=col)
a.scatter([1],[0],color=green,s=85,zorder=5)
a.set(title="Two chords share a symbol",aspect="equal",xlim=(-1.12,1.12),ylim=(-1.17,1.17))
a.axis("off")
rows=read("halfturn-curve")
v=lambda k:np.array([float(r[k]) for r in rows])
for k,col,lab in [("square",gray,"Quarter turn"),("half",orange,"Half turn"),("direct",blue,"Unrestricted")]:
    b.plot(v("even"),100*v(k),color=col,lw=2,label=lab)
b.set(title="Three possible readings at mean 0.5",xlabel="Population in orders zero and two",ylabel="Best error (%)")
b.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"halfturn.png",dpi=180)
