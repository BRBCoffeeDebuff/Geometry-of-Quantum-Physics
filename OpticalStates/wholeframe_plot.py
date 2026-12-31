import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from common import read, ROOT, style, blue, orange, gray, green
style(plt)
rows=[r for r in read("wholeframe-data") if r['analyzer']=='tetra']
fig,(a,b)=plt.subplots(1,2,figsize=(12,4.55),layout='constrained')
for case,label,color in [('bosons','Two photons',orange),('independent','Two independent tags',blue),('steady','Steady power',green)]:
    data=[r for r in rows if r['index']=='0' and r['source']==case]
    a.plot([100*float(r['contamination']) for r in data],[100*float(r['bad']) for r in data],label=label,c=color,lw=2.6)
a.set(xlabel='Replacement of filled pairs (%)', ylabel='Trials outside the six patterns (%)',
      title='What breaks a perfect record?',xlim=(0,100),ylim=(-3,102))
a.legend(loc='upper left',frameon=False,fontsize=9)
for case,label,color in [('bosons','Two photons',orange),('independent','Independent tags',blue),('wave','Pure waves',green)]:
    data=[r for r in rows if r['source']==case and float(r['contamination'])>0]
    b.scatter([float(r['guarantee']) for r in data],[float(r['calibration_loss']) for r in data],
              label=label,c=color,s=25,alpha=.9)
b.plot([1e-5,16],[1e-5,16],ls='--',c=gray,lw=1.6,label='Proved ceiling')
b.set(xlabel='Error bound from the original four meters',ylabel='Sum of four aligned squared errors',
      title='Check the prediction after rotating',xscale='log',yscale='log',xlim=(1e-5,22),ylim=(5e-6,24))
b.legend(loc='lower right',fontsize=9,frameon=False)
fig.savefig(ROOT/'wholeframe.png',dpi=180)
