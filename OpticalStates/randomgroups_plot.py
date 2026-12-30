"""47A. Grouping and direct addressing for the same 20 percent fault."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,blue,orange,green,gray
style(plt)
r=read('randomgroups-data')
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,4.6))
n=np.array([int(x['paths']) for x in r])
for key,c,label in [('clock',green,'Clock on named body'),('balanced',blue,'Balanced groups'),
                    ('singleton',orange,'One versus the rest'),('old',gray,'Two fixed arcs')]:
    v=[float(x[key]) for x in r]
    a.loglog(n,v,c=c,label=label,lw=2.1,marker='o',ms=3)
a.axhline(.0004,c=gray,ls=":")
a.text(3.5,.000065,"Twice the assumed bias",color=gray,fontsize=9.5)
a.set(xlabel="Receiver count",ylabel="Failure probability per launch",ylim=(1.e-11,.3))
a.set_title("Grouping exposes the neighbor split",weight="bold",fontsize=11.6,loc="left")
a.legend(loc="lower left",fontsize=9,frameon=False)
k=r[list(n).index(49)]
for i,(key,col) in enumerate([('moving',gray),('stationary',orange),('balanced',blue)]):
    x=float(k[key])
    b.plot([1.e-9,x],[i,i],lw=3,c=col)
    b.scatter([x],[i],s=57,c=col)
    b.text(x*1.7,i,f"{x:.3g}",va="center",fontsize=10,bbox=dict(ec="none",fc="white",pad=.6))
b.axvline(.0004,c=gray,ls=":",zorder=0,alpha=.6)
b.text(.00062,.35,"Twice the bias",ha="left",color=gray,fontsize=9)
b.set(xscale='log',xlim=(1.e-9,.4),ylim=(-.43,2.43),yticks=[0,1,2],
      yticklabels=['Moving floor','Stationary floor','Example'],xlabel="Failure probability per launch")
b.set_title("The general bounds are much weaker",weight="bold",fontsize=11.6,loc="left")
fig.tight_layout(pad=1.3,w_pad=1.8)
fig.savefig(ROOT/"randomgroups.png",dpi=180)
