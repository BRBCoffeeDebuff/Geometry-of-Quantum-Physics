"""48O. Two input mixtures with identical observed click distributions."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import style,read,ROOT,blue,orange,green,ink,gray
import numpy as np

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.4,4.65),layout="constrained")
t=read("onein-pairs")
for v,c,label in [(.25,green,'One internal state'),(.1875,blue,'Hidden pair correlations')]:
    rows=[r for r in t if float(r['pair'])==v]
    a.plot([100*float(r['r']) for r in rows],[100*float(r['q']) for r in rows],
           color=c,lw=2.8,label=label)
    a.plot([0,100*float(rows[0]['r'])],[0,100*float(rows[0]['q'])],lw=1.5,ls='--',color=c)
x,y=.8*.0759375*100,.8*.748125*100
a.scatter([x],[y],s=70,zorder=4,c=orange)
a.annotate('Same readings',xy=(x,y),xytext=(1,73),arrowprops=dict(arrowstyle="->",color=orange),color=orange)
a.set(xlabel="Both click (%)",ylabel="At least one click (%)",ylim=(0,82))
a.set_title("One splitter after a delay",weight="bold",pad=10)
a.legend(frameon=False,fontsize=9,loc='lower right')
h=np.zeros(2)
for name,c,f in [('Vacuum',gray,[.2,0]),('One photon',green,[0,.4]),('Two photons',blue,[.8,.6])]:
    b.bar([0,1],f,width=.58,color=c,bottom=h)
    for i,u in enumerate(f):
        if u:b.text(i,h[i]+u/2,f"{name}\n{100*u:.0f}%",ha="center",va="center",color="white",weight="bold")
    h+=f
b.set_xticks([0,1],["Correlated pair source","One internal state"])
b.set_yticks([])
b.spines['left'].set_visible(False)
b.set_title("Two sources at the orange point",weight="bold",pad=10)
b.set_xlabel("Incoming pulse composition")
fig.savefig(ROOT/"onein.png",dpi=180)
