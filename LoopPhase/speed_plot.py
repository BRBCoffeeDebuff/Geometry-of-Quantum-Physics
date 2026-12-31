"""29U. One lower bound can be read with a single pulse preparation."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,style,ink,blue,green,gray,orange
from speed import histogram,schedule,peak,B
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,5.14))
fig.subplots_adjust(left=.084,right=.969,wspace=.29,top=.69,bottom=.205)
fig.text(.034,.913,"How fast can the returning wave change?",fontsize=17,weight="bold")
fig.text(.034,.835,"Eight arrival times. Count the fraction that leaves the matched output. One unit of speed is available.",color=gray)
s=np.linspace(0,.82,411)
p=np.array([histogram(8,t) for t in s])
q=np.array([schedule(8,1,t)[0]**2 for t in s])
a.set_title("A fast start, then a correction",loc="left",weight="bold",fontsize=12,pad=12)
a.plot(s,100*(1-p[:,0]),lw=2.4,color=blue,label="Exponential dephasing")
a.plot(s,100*(1-q[:,0]),lw=2.4,color=green,ls="--",label="Bounded interaction")
a.vlines(.25,100*np.sin(.25)**2,100*(1-histogram(8,.25)[0]),color=orange,lw=2)
a.annotate("5.28 points",xy=(.25,8.8),xytext=(.38,4),weight="bold",color=orange,
           arrowprops=dict(arrowstyle="->",color=orange))
a.legend(frameon=False,fontsize=10,loc="upper left")
a.set_ylabel("Outside the matched output (%)")
b.set_title("A limit set by one output",loc="left",weight="bold",fontsize=12,pad=12)
b.plot(s,100*np.abs(p-q).sum(axis=1)/2,lw=3,color=green,label="Worst error over all inputs")
b.plot(s,100*np.maximum(0,1-p[:,0]-np.sin(s)**2),ls="--",lw=1.65,color=orange,label="Unavoidable error")
t,error=peak(8,1)
b.scatter([t],[100*error],s=39,zorder=5,color=orange)
b.text(t+.046,5.43,"5.38%",weight="bold",color=orange)
b.set_ylim(0,6.16)
b.set_ylabel("Channel error (%)")
b.legend(loc="center right",bbox_to_anchor=(1.027,.682),frameon=False,fontsize=9.6)
b.text(.68,.56,"Exact",color=green,weight="bold")
for ax in (a,b):
    ax.set_xlim(0,.82)
    ax.set_ylim(bottom=0)
    ax.set_xlabel("Elapsed time × dephasing rate",labelpad=6)
    ax.grid(axis="y",alpha=.12)
fig.text(.035,.032,"Model calculation. The gap peaks near 0.219. After 0.625 the bounded device produces the target channel at every time.",fontsize=10,color=gray)
fig.savefig(ROOT/"speed.png",dpi=180)
