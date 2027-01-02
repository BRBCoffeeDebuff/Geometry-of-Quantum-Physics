"""51Z. Decision rules for a six-phase witness."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,blue,green,orange,gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.3,4.25),layout="constrained")
x=np.arange(6)*np.pi/3
t=np.linspace(0,2*np.pi,200)
a.plot(np.cos(t),np.sin(t),color=gray,lw=.8)
for i,col in [(0,blue),(1,orange)]:
    u=x[i::2]
    a.scatter(np.cos(u),np.sin(u),color=col,s=88)
    for j,d in enumerate(u):
        a.text(1.25*np.cos(d),1.25*np.sin(d),("A" if i==0 else "B")+str([0,1,2][j] if i==0 else [2,0,1][j]),
               ha="center",va="center",color=col,weight="bold")
for d in x[:3]:
    a.plot([-np.cos(d),np.cos(d)],[-np.sin(d),np.sin(d)],lw=.8,color=gray,ls=":")
a.set(title="Two settings on one dial",aspect="equal",xlim=(-1.6,1.6),ylim=(-1.38,1.38))
a.axis("off")
rows=read("sixclock-loss")
b.plot([100*float(r["eta"]) for r in rows],[100*float(r["risk"]) for r in rows],lw=2,color=blue,label="Separate readings with loss")
b.axhline(100*(.5-np.sqrt(2)/4),ls=":",color=orange,lw=2,label="Best common reading")
b.axhline(14,ls="--",color=gray,label="Conservative test floor")
b.axhline(100*(.5-np.sqrt(6)/6),ls=":",color=green,lw=2,label="Ideal separate readings")
b.set(title="Can one earlier record do both jobs?",xlabel="End-to-end efficiency (%)",ylabel="Average mistakes (%)",ylim=(8,24))
b.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"sixclock.png",dpi=180)
