"""45Y. The two placements of a pair of dimmers."""
import numpy as np
import matplotlib.pyplot as plt
from common import style,ROOT,blue,green,orange,gray,read,ink
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,4.65))
s=1/3
u=np.arange(0,6)
a.plot(u,.25+.5*s**u+.25*s**(2*u),color=ink,lw=2.3,marker="o",label="Total return")
for c,v,w,k in [(blue,.25,1,"Open path"),(green,.5,s,"Interference"),
                (orange,.25,s*s,"Dimmed path")]:
    a.plot(u,v*w**u,ls="--",color=c,marker=".",lw=2,label=k)
a.set(xlabel="Pairs of dimmers on the same path",ylabel="Return per launch",ylim=(-.03,1.04),xticks=u)
a.legend(frameon=False,fontsize=10,loc="upper right")
a.set_title("Three parts of the return fade at different rates",fontsize=11.5,loc="left",weight="bold")
t=np.linspace(0,1,361)
b.axhline(.5*(1+s*s),ls=":",color=gray,lw=2.0,label="Total through, same path")
b.plot(t,.25+.25*s**2+.5*s*np.cos(2*np.pi*t),lw=2.3,c=blue,label="Return, same path")
b.axhline(s,color=green,lw=2,label="Return, opposite paths")
d=[r for r in read("twodimmers-rail") if r["p"]=="0.5" and r["placement"]=="same"]
b.scatter([float(r["phase"])/np.pi for r in d],[float(r["returned"]) for r in d],c=blue,s=31,zorder=5)
b.annotate("Extra turn of π/4",xy=(.25,5/18),xytext=(.34,.43),
           color=orange,arrowprops=dict(arrowstyle="->",color=orange),fontsize=10)
b.set(xlabel="Phase added by each dimmer",ylabel="Fraction per launch",ylim=(.06,.75),xlim=(-.02,1.02))
b.set_xticks([0,.25,.5,.75,1],["0","π/4","π/2","3π/4","π"])
b.legend(frameon=False,fontsize=9.7,loc="upper center",bbox_to_anchor=(.5,.98),ncol=1)
b.set_title("Equal powers can hide a different phase",loc="left",fontsize=11.5,weight="bold")
for ax in (a,b):
    ax.grid(alpha=.13)
fig.tight_layout(pad=1.25,w_pad=2)
fig.savefig(ROOT/"twodimmers.png",dpi=180)
