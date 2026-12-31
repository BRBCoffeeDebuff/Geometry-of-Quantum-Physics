"""38Q. A phase return and the cost of cancelling more sums."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,green,orange,gray,ink

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.9,4.45),layout='constrained')
rows=read('spacing-curve')
x,y,z=np.array([[float(t[k]) for t in rows] for k in ('value','uniform','clock13')])
a.plot(x,z,'--',lw=1.8,color=orange,label='13 equally spaced settings')
a.plot(x,y,lw=2.3,color=blue,label='Full interval')
a.scatter(range(1,13),[0.]*12,color=ink,s=15,zorder=4)
a.scatter(np.sqrt(2),np.sinc(np.sqrt(2))**2,color=green,s=40,zorder=5)
a.annotate('4.71% at √2',xy=(np.sqrt(2),.0471),xytext=(2.1,.29),
           color=green,arrowprops=dict(arrowstyle='->',color=green))
a.annotate('False blank at 13',xy=(12.92,.97),xytext=(6.8,.64),
           color=orange,arrowprops=dict(arrowstyle='->',color=orange))
a.set(xlim=(0,14),ylim=(-.04,1.04),xticks=[0,2,4,6,8,10,12,14],
      xlabel='Total input in calibrated units',ylabel='Probability of a blank')
a.set_title('Which inputs return to ready?',loc='left',pad=12)
a.legend(frameon=False,loc='upper center',fontsize=10)
for name,label,c in [('irrational','1 and √2',orange),('half','1 and 1.5',green),
                     ('common','1 and 2',blue)]:
    r=[v for v in read('spacing-sums') if v['family']==name]
    x,y=np.array([[float(t[k]) for t in r] for k in ('copies','width_lower')])
    b.plot(x,y/(2*np.pi),'o-',color=c,label=label,lw=2)
b.set(xlabel='Maximum number of contributions',ylabel='Necessary span in turns (lower bound)',
      xticks=x,ylim=(-.55,21))
b.axhline(1,color=gray,alpha=.4,ls=':',zorder=0)
b.legend(loc='upper left',frameon=False)
b.set_title('One clock must work for every sum',loc='left',pad=12)
b.text(33,4.45,'Two finite limits',color=gray,fontsize=10)
b.annotate('2 turns',xy=(80,1.9238),xytext=(64,3.25),color=green,
           arrowprops=dict(arrowstyle='-',color=green))
b.text(61,-.20,'1 turn',color=blue,fontsize=10)
fig.savefig(ROOT/'spacing.png',dpi=180)
