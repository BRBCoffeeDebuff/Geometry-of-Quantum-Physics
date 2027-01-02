"""50C. The classical branch must retain some directional information."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from math import pi
import numpy as np
from common import ROOT,style,blue,orange,gray
from trinecut import U,analytic,capacity,trivial,F
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(9.8,4.1),width_ratios=[.8,1.22],layout="constrained")
s=np.linspace(0,2*pi,241)
a.plot(np.cos(s),np.sin(s),lw=.8,color=gray)
for i,(x,y) in enumerate(U):
    a.annotate("",xy=(x,y),xytext=(0,0),arrowprops=dict(arrowstyle="->",lw=2.2,color=blue))
    a.text(1.15*x,1.15*y,str(i+1),ha="center",va="center")
a.plot(.5*np.cos(s),.5*np.sin(s),lw=1.6,color=orange)
a.set(aspect="equal",xlim=(-1.25,1.25),ylim=(-1.25,1.25))
a.axis("off")
a.set_title("Three possible early messages",weight="bold",fontsize=12)
q=np.linspace(45,135,201)
m=[analytic([0.,0.,x*pi/180]) for x in q]
b.plot(q,[100*trivial(E) for E in m],lw=2.2,c=orange,label="Ignore input")
b.plot(q,[100*sum(capacity(E)) for E in m],lw=2.2,c=blue,label="Use three symbols")
b.axhline(100*F,color=gray,ls="--",label="Required fraction")
b.set(xlabel="Last dial relative to two aligned dials (degrees)",ylabel="Available fraction (%)",
      xticks=[45,60,75,90,105,120,135],ylim=(0,25))
b.legend(loc="upper center",frameon=False,fontsize=9)
b.set_title("The earlier measurement covers the gap",weight="bold",fontsize=12)
fig.savefig(ROOT/"trinecut.png",dpi=180)
