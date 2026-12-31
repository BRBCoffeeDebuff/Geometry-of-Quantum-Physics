"""38S. A near-perfect hit can hide a near-perfect false blank."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,orange,green,gray,ink

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.5,4.45),layout='constrained')
r=read('moving-trace')
for n,col in [(1,blue),(2,orange)]:
    rows=[t for t in r if t['kinetic_active']=='1' and t['n']==str(n)]
    tm,x,y=np.array([[float(t[k]) for t in rows] for k in ('time','plus','zero')])
    x=np.r_[0,x]
    tm=np.r_[0,tm/tm[-1]]
    a.plot(tm,x,color=col,lw=2.4,label='Input '+str(n))
    a.plot(tm,np.sin(n*np.pi*tm/2)**2,color=col,ls='--',lw=1.)
a.set(xlim=(0,1.03),ylim=(-.02,1.06),xlabel='Fraction of the drive completed',
      ylabel='Probability of momentum +1')
a.text(.015,.92,'Input 2',color=orange)
a.text(.38,.23,'Input 1',color=blue)
a.text(.027,.81,'Dashed curves use\nonly two states',color=gray,fontsize=9.5)
a.set_title('The second input turns back',loc='left',pad=12)
rows=read('moving-data')
for n,key,col,label in [(1,'plus',blue,'Input 1 reaches +1'),(2,'zero',orange,'Input 2 returns to zero')]:
    pts=np.array(sorted([(float(t['time'])/(2*np.pi),float(t[key])) for t in rows
                    if t['n']==str(n) and float(t['g']) not in [.07,.11]]))
    b.semilogx(*pts.T,color=col,marker='o',lw=2,ms=5,label=label)
b.axhline(1,ls=':',color=gray,lw=1.)
b.set(xlim=(1.75,36),ylim=(.935,1.005),xlabel='Turns of the potential at the chosen strength',
      ylabel='Final probability')
b.set_xticks(pts[:,0],[2,4,8,16,32])
b.minorticks_off()
b.legend(loc='lower right',frameon=False)
b.text(2.12,.987,'99.23%',color=blue)
b.text(2.16,.941,'94.12%',color=orange)
b.set_title('A longer, weaker drive sharpens both',loc='left',pad=12)
fig.savefig(ROOT/'moving.png',dpi=180)
