"""38R. The return of the clock and cost of concentrating one momentum."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,green,orange,gray,ink

style(plt)
fig,(a,b,c)=plt.subplots(1,3,figsize=(13.25,4.35),layout="constrained")
a.plot([0,1],[0,1],color=gray,lw=1.8,ls='--',label='Jump at the cut')
a.plot([0,.9,1],[0,1,0],color=orange,lw=2.35,label='Short return')
a.plot([0,.5,1],[0,1,0],color=blue,lw=2.3,label='Equal slopes')
a.set(xlabel='Position around the ring (turns)',ylabel='Applied phase (turns)',
      xlim=(0,1),ylim=(0,1.05))
a.text(.06,.79,'Equal slopes',color=blue,fontsize=10)
a.text(.41,.24,'Short return',color=orange,fontsize=10)
a.annotate('',xy=(.94,.58),xytext=(.69,.28),arrowprops=dict(arrowstyle='->',color=orange))
a.set_title('Same blank probability',loc='left',pad=10)
rows=read('fold-orders')
for d,col,offset in [(.1,orange,-.15),(.5,blue,.15)]:
    r=[t for t in rows if float(t['fall'])==d and -14<=float(t['k'])<=5]
    x,y=np.array([[int(t['k'])+offset,float(t['exact'])] for t in r]).T
    b.bar(x,y,width=.31,color=col)
b.axvline(0,color=gray,alpha=.3,lw=.9)
b.set(xlabel='Angular momentum in units of ℏ',ylabel='Probability',xticks=[-12,-8,-4,0,4],
      xlim=(-14.6,5.6),ylim=(0,.87))
b.set_title('Different transfers',loc='left',pad=10)
b.annotate('79.96% at +1',xy=(.85,.795),xytext=(-11.8,.68),color=orange,
           arrowprops=dict(arrowstyle='->',color=orange),fontsize=10)
b.text(-13.85,.36,'Both means\nare zero',color=ink)
r=read('fold-price')
for label,j,k,col in [('Linear return','simple_loss','simple_product',orange),
                      ('Shaped return','loss','product',green)]:
    x,y=np.array([[float(t[j]),float(t[k])] for t in r]).T
    c.semilogx(x,y,'o-',color=col,ms=4,lw=1.9,label=label)
c.axhline(16/np.pi**2,ls='--',color=gray)
c.text(.000055,1.68,'Limit 16/π²',color=gray,fontsize=10)
c.set(xlabel='Chance of missing +1',ylabel='Kinetic cost × miss probability',
      ylim=(1.52,2.4))
c.legend(frameon=False,loc='upper left',fontsize=9.5)
c.set_title('The price of accuracy',loc='left',pad=10)
fig.savefig(ROOT/'fold.png',dpi=180)
