"""51X. A triangular receiver and its rotations."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,blue,green,orange,gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.2,4.3),layout="constrained")
t=np.linspace(0,2*np.pi,300)
a.plot(np.cos(t),np.sin(t),color=gray,lw=.8,alpha=.5)
for group,col in zip(np.array_split(np.arange(8),3),[blue,orange,green]):
    z=np.exp(2j*np.pi*group/8)
    a.scatter(z.real,z.imag,color=col,s=55)
    p=z.sum()/3
    a.arrow(0,0,p.real,p.imag,color=col,head_width=.05,width=.015,length_includes_head=True)
a.set(title="Eight orientations, three messages",aspect="equal",xlim=(-1.15,1.15),ylim=(-1.15,1.15))
a.axis("off")
rows=read("polyclock-curve")
v=lambda k:np.array([float(r[k]) for r in rows])
b.semilogx(v("q"),100*v("rate"),"o-",ms=3,color=blue,label="Finite rotation group")
b.plot(v("q"),100*v("continuous"),ls=":",color=orange,label="All rotations")
b.set(xlabel="Number of equally spaced rotations",ylabel="Best error (%)",title="Rotational symmetry changes the best score",
      xticks=[3,4,6,10,20,40,70],xticklabels=[3,4,6,10,20,40,70],ylim=(10,19.5))
b.legend(frameon=False,fontsize=9,loc="lower right")
fig.savefig(ROOT/"polyclock.png",dpi=180)
