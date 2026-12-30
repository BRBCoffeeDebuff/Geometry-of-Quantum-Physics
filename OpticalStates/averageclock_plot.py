"""46R. Clock sensitivity and the moment bound."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,gray,orange,green
from averageclock import join
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,4.6))
t=read('averageclock-test')[2]
q=float(t['theta'])
s=join(q)
u=np.linspace(0,1,601)
f=np.sin(q*u/2)**2
a.plot(u,f,c=blue,lw=2.5,label="Clock failure for one energy")
a.plot([s,1],np.sin(q*np.array([s,1])/2)**2,c=orange,lw=2.5,
       label="Cheapest mixture past contact")
a.plot([.095,.095,0],[0,float(t['rate']),float(t['rate'])],c=gray,ls=':')
a.scatter(.095,float(t['rate']),s=42,c=orange,zorder=5)
a.annotate("4.05% floor",(.095,float(t['rate'])),(.075,.46),
           arrowprops=dict(arrowstyle="->",color=gray),color=orange)
a.set(xlim=(0,1.01),ylim=(-.02,1.06),xlabel="Shortfall below the target, in target units",
      ylabel="Failure probability")
a.legend(frameon=False,loc="lower right",fontsize=9)
a.set_title("Which energies hide a shortfall best?",loc="left",weight="bold",fontsize=11.7)
rows=read('averageclock-scan')
for d,col in [(.05,gray),(.2,blue),(.5,orange),(1.,green)]:
    rr=[x for x in rows if float(x['D'])==d]
    b.plot([float(x['theta'])/(2*np.pi) for x in rr],[100*float(x['floor']) for x in rr],
           lw=2.4,c=col,label=f"{100*d:.0f}% deviation")
b.set(yscale='log',ylim=(.01,75),xlim=(0,1),xlabel="Delay in turns at the target energy",
      ylabel="Minimum failure probability (%)")
b.set_yticks([.01,.1,1,10,50],labels=['0.01','0.1','1','10','50'])
b.legend(frameon=False,loc='lower center',ncol=2,fontsize=9,columnspacing=1.2)
b.set_title("A full turn loses the guarantee",loc="left",weight="bold",fontsize=11.7)
fig.tight_layout(pad=1.3,w_pad=2.2)
fig.savefig(ROOT/"averageclock.png",dpi=180)
