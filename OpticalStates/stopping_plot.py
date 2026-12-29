"""38P. Why repeating a resonant shot misses photons."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,blue,green,orange,gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,4.7),layout='constrained')
data=read('stopping-number')[:17]
x=np.arange(1,17)
for k,name,color in [('repeat','Repeat one pulse',orange),('designed','Vary the duration',blue)]:
    y=[float(row[k]) for row in data[1:]]
    a.vlines(x,0,y,lw=2,color=color)
    a.scatter(x,y,s=35,color=color,label=name,zorder=3)
a.legend(frameon=False,loc='upper center',bbox_to_anchor=(.53,.97))
a.set(xlabel='Photons initially present',ylabel='Chance of missing all photons',
      xlim=(.4,16.6),ylim=(-.045,1.08),xticks=[1,2,4,6,8,10,12,14,16])
a.text(7.2,.58,'Four and sixteen\nalways escape',color=orange,ha='center')
a.annotate('',xy=(4,1),xytext=(7,.71),arrowprops=dict(arrowstyle='->',color=orange))
a.set_title('Fifteen probes, two schedules',loc='left',pad=12)
rows=read('stopping-trace')
for k,name,color in [('identical','Repeat one pulse',orange),('minimum','Short pulses last',blue),
                     ('reverse','Short pulses first',green)]:
    y=[float(row['excess']) for row in rows if row['control']==k and row['mean']=='8']
    b.semilogy(range(16),[1-np.exp(-8)]+y,lw=2,color=color,label=name,marker='o',ms=3.5)
b.set(xlabel='Probes already read',ylabel='Nonempty input and still no signal',
      xticks=[0,3,6,9,12,15],ylim=(1.e-13,3))
b.legend(loc='lower left',frameon=False)
b.set_title('A coherent pulse of mean number eight',loc='left',pad=12)
fig.savefig(ROOT/'stopping.png',dpi=180)
