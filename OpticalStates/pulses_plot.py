"""38O. Matching the blank probability can hide a recurrence."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,green,orange,gray,ink

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.7,4.65),layout="constrained",
                       gridspec_kw={"width_ratios":[1.2,1]})
rows=read('pulses-trace')
for n,col in [(4,orange),(12,blue)]:
    r=[z for z in rows if int(z['n'])==n]
    x,y,g=np.array([[float(z[k]) for z in r] for k in ('x','actual','gaussian')])
    a.plot(x,y,color=col,lw=2.5,label=str(n)+' pushes')
a.plot(x,g,'--',color=ink,label="Exact Gaussian",lw=1.75)
a.legend(loc='upper center',frameon=False)
a.axvspan(0,6,color=blue,alpha=.055)
a.text(3,.40,'Test interval',color=gray,ha='center',fontsize=10)
a.annotate('The detector\nreturns to ready',xy=(15.62,.99),xytext=(10.35,.62),
           arrowprops=dict(arrowstyle='->',color=blue),color=blue)
a.set(xlabel='Quadrature value  x',ylabel='Blank probability',ylim=(-.02,1.05),xlim=(0,16))
a.set_title('Two states can look like an oscillator',loc='left',pad=11)
r=read('pulses-data')
n,e,bound,raw=np.array([[float(z[k]) for z in r] for k in
                       ('n','interval_error','bound','unrefined_error')])
b.semilogy(n,bound,color=green,lw=1.8,label='Exact construction bound')
b.semilogy(n,e,'o-',color=blue,label='Simulated mismatch',lw=1.6,ms=4)
b.semilogy(n,raw,'x--',color=orange,label='Initial numerical error',lw=1.1)
b.legend(loc='lower left',bbox_to_anchor=(.00,.075),frameon=True,
         framealpha=1.,edgecolor='none',fontsize=9.4)
b.annotate('Roundoff overtakes\nthe design at 20',xy=(19.85,e[-1]),xytext=(11.65,1.e-4),
           color=gray,fontsize=10,arrowprops=dict(arrowstyle='->',color=gray))
b.set(xlabel='Number of pushes of width 0.4',ylabel='Absolute error',xticks=[1,4,8,12,16,20],
      ylim=(1.e-16,6))
b.set_title('Error on the interval from −6 to 6',loc='left',pad=11)
fig.savefig(ROOT/'pulses.png',dpi=180)
