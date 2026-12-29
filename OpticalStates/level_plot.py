"""38N. Leakage from a target level and a two-width test."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,green,orange,gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.9,4.8),layout="constrained")
rows=read('level-data')[:9]
d,y,l,u=[np.array([float(r[k]) for r in rows]) for k in ('rank','lost_given','lower','upper')]
S=1-1/np.sqrt(2)
a.fill_between(d,l/S, u/S,color='#e2edf4')
a.semilogy(d,y,marker='o',color=blue,lw=2.3)
a.text(1.15,.58,'33.03% outside at rank one',color=blue,fontsize=10)
a.annotate('0.49% at rank four',xy=(4,y[3]),xytext=(4.75,.055),
           color=blue,arrowprops=dict(arrowstyle='->',color=blue))
a.text(1.3,6e-5,'Shading shows the\ntwo analytic bounds',color=gray)
a.set(xlabel='Distinct states sharing the chosen action',xticks=d,
      ylabel='Fraction of signals outside the level',ylim=(1e-6,1.25))
a.set_title('Finite capacity always leaves a tail',loc='left',pad=13)
x=np.linspace(.5,.87,371)
c=x*x+(1-x)**2
v=x/np.sqrt(2-x*x)
b.fill_between(x,.36,c,color='#f8e7df')
b.plot(x,c,color=orange,lw=2.25)
b.plot(x,v,color=green,lw=2.4)
t=1/np.sqrt(2)
b.scatter(t,1/np.sqrt(3),s=55,zorder=5,color=green,edgecolor='white')
b.annotate("Tested calibration",xy=(t,1/np.sqrt(3)),xytext=(.51,.712),
           arrowprops=dict(arrowstyle='->',color=green),color=green)
b.text(.683,.42,'Incompatible with just\none signal state',ha='center',color=orange)
b.text(.732,.725,'Gaussian law',color=green,rotation=35,fontsize=10)
b.set(xlim=(.5,.87),ylim=(.36,.81),xlabel='Blank rate with vacuum input',
      ylabel='Blank rate after doubling the variance')
b.set_title('Two return rates can expose leakage',loc='left',pad=13)
fig.savefig(ROOT/'level.png',dpi=180)
