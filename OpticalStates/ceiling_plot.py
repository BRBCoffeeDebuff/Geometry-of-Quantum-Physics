"""38M. Vacuum tail witness and the cost of approaching the free optimum."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,orange,green,gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12,4.8),layout="constrained")
d=read('ceiling-test')[0]
t,e=[float(d[k]) for k in ('threshold','eta')]
x=np.linspace(1.25,3.75,600)
g=np.sqrt(2/np.pi)*np.exp(-x*x/2)
p=1-1/np.sqrt(2)
y=p*g*(1+e*(x*x-1))
a.plot(x,100*g,c=blue,lw=2.35)
a.plot(x,100*y,c=orange,lw=2.35)
a.fill_between(x,100*g,100*y,where=x>=t,color=orange,alpha=.28)
a.axvline(t,ymax=.4,color=gray,ls='--',lw=1.1)
a.annotate('All vacuum trials',xy=(1.38,30.8),xytext=(1.9,34),arrowprops=dict(arrowstyle='->',color=blue),color=blue)
a.annotate('Signals alone with\none excitation each',xy=(1.48,100*np.interp(1.48,x,y)),
           xytext=(2.28,24),arrowprops=dict(arrowstyle='->',color=orange),
           color=orange)
a.annotate('Excess of 1.84 points',xy=(2.47,4.6),xytext=(2.26,13.5),
           arrowprops=dict(arrowstyle='->',color=orange),color=orange)
a.set(xlabel='Absolute reading in vacuum standard deviations',
      ylabel='Density (% of all attempts per unit)',xlim=(1.25,3.75),ylim=(-.5,38.5))
a.set_title('The signal tail cannot fit',loc='left',pad=12)
r=[q for q in read('ceiling-ramp') if abs(float(q['rate'])-p)<1e-6 and q['n']=='80']
z,w=[np.array([float(v[k]) for v in r]) for k in ('fidelity_gap','mean')]
b.plot(-np.log10(z),w,'o-',lw=2.25,c=green,ms=5)
b.text(5,1.21,'Finite-cost two-outcome filter',c=green)
b.text(10,.75,'Each step right cuts the gap\nby another factor of ten',color=gray)
b.set(xlabel='Negative base-10 log of gap to best fraction',
      ylabel='Mean occupation per attempt',xlim=(4,21),ylim=(.6,1.4))
b.set_title('Approaching the ceiling costs more',loc='left',pad=12)
fig.savefig(ROOT/'ceiling.png',dpi=180)
