"""48I. A mean of one and the least squared miss for two controls."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,style,ROOT,ink,blue,orange,green

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.2),layout="constrained")
p=[float(r['prob']) for r in read("twopay-counts")]
v=p[:4]+[sum(p[4:])]
bars=a.bar(range(5),v,color=[blue,green,blue,blue,blue],width=.72)
a.bar_label(bars,labels=[f'{x:.1%}' for x in v],padding=4)
a.set_xticks(range(5),['0','1','2','3','4+'])
a.set(xlabel="Excitations transferred",ylabel="Probability",ylim=(0,.45))
a.set_title("An exact mean of one, with 32 available",weight='bold',pad=11)
s=read("twopay-data")
for case,c,label,ls in [('unit',green,'One on both paths','-'),('half',blue,'Half-turn settings','-'),('idle',orange,'Only one active setting','-')]:
    rows=[r for r in s if r['case']==case]
    b.semilogx([float(r['N']) for r in rows],[float(r['optimal']) for r in rows],marker='.',color=c,label=label,ls=ls)
    b.axhline(float(rows[-1]['limit']),c=c,ls=':',lw=1.3)
b.set(xlabel="Joint excitation count",ylabel="Minimum sum of squared misses",ylim=(-.12,3.55))
b.set_title("One preparation for two controls",weight='bold',pad=11)
b.legend(frameon=False,fontsize=9,loc='center right',bbox_to_anchor=(1,.30))
fig.savefig(ROOT/"twopay.png",dpi=180)
