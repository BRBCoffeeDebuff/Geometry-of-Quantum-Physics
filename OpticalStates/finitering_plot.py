"""48G. Exact memory dimension, approximate recovery and the energy bill."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,style,ROOT,blue,green,orange,gray,ink

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.25),layout='constrained')
rows=read("finitering-data")
for name,c,label in [('planar',green,'Planar squeezing'),('equal',blue,'Balanced coherent spin'),
                     ('filled',orange,'All in store')]:
    s=[r for r in rows if r['case']==name]
    a.semilogx([float(r['N']) for r in s],[float(r['return_prob']) for r in s],
               color=c,lw=2,marker='.',label=label)
a.set(ylabel='Return with fixed phase adjustments',xlabel='Joint excitation count',ylim=(.43,1.015))
a.set_title("The starting state changes the answer",weight='bold',pad=10)
a.legend(frameon=False,loc='center right',bbox_to_anchor=(1,.388),fontsize=9)
s=[r for r in rows if r['case']=='planar']
for key,c,label in [('initial_spread',blue,'Initial standard deviation'),('gainU',orange,'Mean gain on one path')]:
    b.loglog([float(r['N']) for r in s],[float(r[key]) for r in s],color=c,marker='.',label=label)
b.set(xlabel="Joint excitation count",ylabel="Receiver excitation units")
b.set_title("The uncertainty grows faster than the gain",weight='bold',pad=10)
b.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"finitering.png",dpi=180)
