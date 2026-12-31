"""48N. Label sensitivity and the price of correlated control."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import style,read,ROOT,blue,orange,green,ink
import numpy as np

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.35),layout="constrained")
s=[r for r in read("slotphase-data") if (int(r['M']),int(r['k']))==(4,3)]
for i,key,c,label in [(0,"any_label",blue,"Unrestricted labels"),(1,"single_label",green,"One internal state")]:
    a.bar(np.arange(4)+(i-.5)*.37,[100*float(r[key]) for r in s],width=.37,color=c,label=label)
a.set_xticks(range(4),['Common','Two','Three','Four'])
a.set(xlabel='Common phase or values per time slot',ylabel="Minimum alarm rate (%)",ylim=(0,15.8))
a.set_title("Three photons in four time slots",weight='bold',pad=11)
a.legend(frameon=False,fontsize=9,loc='upper left')
s=read('slotphase-bounds')
for key,c,label in [('symmetric',green,'One internal state'),('arbitrary',blue,'Unrestricted labels'),
                     ('common',orange,'One common phase')]:
    b.semilogy([int(r['k']) for r in s],[float(r[key]) for r in s],color=c,lw=2,label=label,marker='o')
b.set(xlabel="Number of photons to expose",ylabel="Guaranteed probability")
b.set_title("Across pulses of arbitrary length",weight="bold",pad=11)
b.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"slotphase.png",dpi=180)
