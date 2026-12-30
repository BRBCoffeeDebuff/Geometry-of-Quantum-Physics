"""48Z. The four arrows and the two different positivity boundaries."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import style,read,ROOT,blue,orange,green,gray
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,4.75),layout="constrained")
t=np.linspace(0,2*np.pi,401)
a.plot(np.cos(t),np.sin(t),color=gray)
a.axvline(0,lw=.7,color=gray)
a.axhline(0,lw=.7,color=gray)
for x in [-1,1]:
    for y in [-1,1]:
        p=np.array([x,y])/np.sqrt(2)
        a.annotate("",xy=p,xytext=(0,0),arrowprops=dict(arrowstyle="-|>",color=blue,lw=2.5))
        a.scatter(*p,s=35,color=blue)
a.set(xlim=(-1.1,1.1),ylim=(-1.1,1.1),aspect='equal',xticks=[],yticks=[])
for s in a.spines.values():s.set_visible(False)
a.set_title("Four shared arrows at the pair limit",weight="bold",pad=7,fontsize=13)
a.set_xlabel("One arrow chosen uniformly for both marks")
r=read('twoangles-bounds')
for k,label,c in [('affine_required','Mixture-preserving rule',orange),('bell_length','Pair-specific construction',blue)]:
    b.plot([float(q["overlap"]) for q in r],[float(q[k]) for q in r],color=c,lw=2.5,label=label)
b.axhline(1,ls='--',color=green,label='Largest valid length')
for x,c in [(.5,orange),(1/np.sqrt(2),blue)]:
    b.plot(x,1,'o',color=c)
    b.vlines(x,0,1,color=c,ls=":")
b.set(xticks=[0,.25,.5,1/np.sqrt(2),1],xticklabels=['0','.25','.50','.707','1'],ylim=(0,2.1),
      ylabel='Required contrast in the construction',xlabel='Path overlap')
b.legend(loc='upper left',fontsize=9,frameon=False)
b.set_title("Does a mixture keep the same rule?",weight="bold",pad=9,fontsize=13)
fig.savefig(ROOT/"twoangles.png",dpi=180)
