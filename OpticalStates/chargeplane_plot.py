"""40X. Two-column test against all compact current planes, plus counterexamples."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,style,read,blue,ink,green,gray,orange
style(plt)
rows=read("chargeplane-curve")
def column(name):
    return np.array([float(r[name]) for r in rows])
fig,(a,b)=plt.subplots(1,2,figsize=(11.4,4.5),gridspec_kw={"width_ratios":[1.36,1]})
t=column('angle')
a.plot(t,column('hexagon'),color=blue,label="Hexagonal lattice",lw=2)
a.plot(t,column('square'),'--',color=orange,label="Square lattice",lw=2)
a.fill_between(t,column('all'),1,alpha=.13,color=ink)
a.scatter([30],[.75],color=ink,zorder=5)
a.annotate("75% ceiling",xy=(30,.75),xytext=(36,.65),color=ink,arrowprops={"arrowstyle":"->","color":ink})
a.set(xlim=(0,90),ylim=(.46,1.025),xticks=range(0,91,15),xlabel="Target angle (degrees)",
      ylabel="Best reference test probability",title="Two independent charge directions")
a.legend(frameon=False,loc="lower left",fontsize=10)
control=read("chargeplane-controls")
choose=[r for r in control if r['target']=='primary' and
        (r['example'] in ['mirror','free','hex'] or (r['example']=='cycle' and r['modes']=='12'))]
x=np.arange(len(choose))
b.bar(x-.175,[float(r['power']) for r in choose],width=.35,color=blue,label="First port power")
b.bar(x+.175,[float(r['probability']) for r in choose],width=.35,color=green,label="Reference test")
b.text(1+.175,.017,"0",ha='center',color=green)
b.set(xticks=x,xticklabels=["Free\nrotation","Mirror","60°\nrotation","12-mode\ncycle"],ylim=(0,1.27),
       yticks=[0,.25,.5,.75,1],title="Ways to imitate 30°")
b.legend(frameon=False,ncol=2,loc="upper center",fontsize=9)
fig.tight_layout(w_pad=2)
fig.savefig(ROOT/"chargeplane.png",dpi=180)
