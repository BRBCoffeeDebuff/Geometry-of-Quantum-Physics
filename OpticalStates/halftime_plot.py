import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
from matplotlib.patches import FancyArrowPatch
from common import read,ROOT,style,blue,green,orange,gray,ink

style(plt)
fig=plt.figure(figsize=(11.2,4.6),layout="constrained")
gs=fig.add_gridspec(1,2,width_ratios=[1.,1.32])
ax=fig.add_subplot(gs[0,0])
ax.set(xlim=(-.05,3.1),ylim=(-.08,2.87),title="Two directions in channel space")
ax.set_aspect("equal")
ax.axis("off")
for d,y,label in [(0,2.27,"No delay"),(.25,1.34,"Quarter period"),(.5,.41,"Half period")]:
    a=np.pi/4-np.pi*d/2
    ax.text(0,y,label,va="center",fontsize=11)
    for sign,c in [(1,orange),(-1,blue)]:
        off=sign*.018 if not a else 0.
        ax.add_patch(FancyArrowPatch((1.5,y+off),(1.5+.55*np.cos(a),y+off+sign*.55*np.sin(a)),
                    arrowstyle="-|>",mutation_scale=15,lw=2.2,color=c))
    ax.text(2.8,y,str(round(90-180*d))+"°",ha="right",va="center",color=gray)
ax.text(1.2,2.72,"Particle",color=blue,ha="right")
ax.text(1.96,2.72,"Vacancy",color=orange)
ax.text(1.5,-.01,"Angular separation after the mixer",ha="center",fontsize=10,color=gray)
bx=fig.add_subplot(gs[0,1])
a=read("halftime-data")
x=[float(t["delay"]) for t in a if float(t["delay"])<=.5]
for key,c,label in [("bank",green,"Either stream"),("first",blue,"Specified stream")]:
    y=[float(t[key]) for t in a[:len(x)]]
    bx.plot(x,y,color=c,lw=2.2,label=label)
    bx.scatter(x[::50],y[::50],color=c,s=29,zorder=4)
bx.axvline(.25,ls=":",color=gray,alpha=.7)
bx.annotate("72.86%",(.25,float(a[50]["first"])),(.286,.58),color=blue,arrowprops=dict(arrowstyle="->",color=blue))
bx.set(xlim=(-.01,.51),ylim=(.2,1.04),xticks=[0,.125,.25,.375,.5],
       xlabel="Allowed delay span in periods",title="Best probability of one wave quantum")
bx.xaxis.set_major_formatter(PercentFormatter(1))
bx.yaxis.set_major_formatter(PercentFormatter(1))
bx.legend(frameon=False,loc="lower right")
fig.savefig(ROOT/"halftime.png",dpi=180)
