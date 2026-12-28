"""32D. A coherent recombination limits the incident energy in either arm."""
from common import ROOT,read,style,blue,green,gray,orange,ink
import numpy as np
import matplotlib.pyplot as plt

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.4,6.35))
fig.subplots_adjust(left=.085,right=.966,top=.732,bottom=.262,wspace=.295)
fig.text(.032,.93,"How much could one arm have delivered?",size=16,weight="bold")
fig.text(.032,.853,"Measure both energies after recombination. On separate, randomly chosen launches, let the two pads absorb the arms directly.",color=gray)
x=np.linspace(0,.5,501)
y=.5+np.sqrt(x*(1-x))
a.fill_between(x,y,0,color="#d9eee8")
a.plot(x,y,lw=2.6,color=green)
a.scatter([0,.1,.5],[.5,.8,1],color=green,s=36,zorder=5)
a.text(.238,.428,"Allowed for a wave",ha="center",color=green,weight="bold")
a.text(.238,.335,"with no other supply",ha="center",color=green)
a.annotate("Perfect cancellation",xy=(0,.5),xytext=(.010,.925),
           arrowprops=dict(arrowstyle="->",color=orange),color=orange,size=9.6)
a.text(.113,.739,"10% dark allows 80%",color=green,size=9.5)
a.set(xlim=(-.008,.51),ylim=(0,1.07),xlabel="Smaller output energy as a fraction of total",ylabel="Largest possible share in a chosen pad")
a.set_title("The limit for one classical field pair",weight="bold",loc="left",size=12,pad=15)
t=read("budget-data")
def survival(name):
    sample=[(float(r["value"]),float(r["mass"])) for r in t if r["setting"]==name]
    return np.array([100*sum(w for v,w in sample if v>u+1e-9) for u in (0,.5,1,2)])
r=np.array([0,.5,1,2])
m=survival("pad")
q=survival("mix")
b.fill_between(r,np.maximum(m,q),q,step="post",color="#f4dacc")
b.step(r,m,where="post",lw=2.8,color=blue,label="Marked pad")
b.step(r,q,where="post",lw=2.1,color=green,ls="--",label="Wave limit")
b.text(.75,54,"Gap",ha="center",weight="bold",color=orange)
b.text(.75,44,"in the",ha="center",color=orange)
b.text(.75,34,"two tails",ha="center",color=orange)
b.text(1.096,64,"Area requires at least",size=10,color=orange)
b.text(1.096,54,"0.439 extra units",weight="bold",size=10,color=orange)
b.text(1.096,44,"per launch",size=10,color=orange)
b.set(xlim=(0,2.03),ylim=(-4,100),xticks=r,xlabel="Energy threshold in reference units",ylabel="Launches above threshold (%)")
b.set_title("Reference photon mixture before readout error",weight="bold",loc="left",size=12,pad=15)
b.legend(frameon=False,ncol=2,loc="lower center",bbox_to_anchor=(.5,-.318),fontsize=10)
fig.text(.032,.043,"Both samples include every launch. The area uses only the positive difference in tail probabilities. Energy stored elsewhere can supply the gap.",size=10,color=gray)
fig.savefig(ROOT/"budget.png",dpi=180)
