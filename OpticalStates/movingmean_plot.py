"""46T. The sector inequality and drive counterexample."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,gray,orange,green
from movingmean import q
style(plt)
fig,(a,p)=plt.subplots(1,2,figsize=(11.9,4.7))
rows=sorted(read('movingmean-data'),key=lambda r:float(r['t']))
t=np.array([float(i['t']) for i in rows])
for key,c,label in [('separate',orange,'Allow separate budgets'),('shared',blue,'Spend one common budget')]:
    y=np.array([float(i[key]) for i in rows])
    a.plot(t/q,(y-t)/q,color=c,label=label,lw=2.4)
a.axhline(0,c=gray,ls=":",lw=1.4)
a.scatter(1,0,c=blue,zorder=5,s=44)
a.annotate('Whole target',(1.,0),(.38,.21),arrowprops=dict(arrowstyle='->',color=gray))
a.set(xlim=(0,2.86),ylim=(-.84,.55),xlabel="Conserved energy in target units",
      ylabel="Upper estimate minus available energy")
a.legend(frameon=False,loc='lower left',fontsize=9.5)
a.set_title("Why the two curves must share a budget",loc='left',weight="bold",fontsize=11.7)
x=np.linspace(0,1,401)
for f,col in [(.5,blue),(.1,green),(.01,orange)]:
    # Exact physical energy along the driven solution in the rotating basis.
    y=f+(15/f)*((16-(1-f)**2)/16)*np.sin(2*np.pi*x)**2
    p.semilogy(x,y,c=col,lw=2.1,label=f'Initial mean {f:g}')
p.set(xlim=(0,1),xlabel='Time within the phase intervention',ylabel='Driven energy in target units')
p.set_title("An unaccounted drive can fake the phase",loc='left',weight="bold",fontsize=11.7)
p.legend(loc='upper center',frameon=False,fontsize=9,ncol=3,columnspacing=.7)
p.set_ylim(.006,14000)
fig.tight_layout(pad=1.3,w_pad=2.1)
fig.savefig(ROOT/"movingmean.png",dpi=180)
