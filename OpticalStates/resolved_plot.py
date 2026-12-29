"""41D. Compare the charge displacement and one density-mode count."""
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np
from common import ROOT,style,read,blue,orange,green,gray,ink
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(10.6,4.2))
rows=read("resolved-curve")
for j,c in [(1,blue),(2,orange),(3,green)]:
    data=[r for r in rows if int(r["shift"])==j]
    a.plot([float(r["deg"]) for r in data],[float(r["one"]) for r in data],
           color=c,lw=2.1,label=f"{j} step"+("s" if j>1 else ""))
a.set(xticks=range(0,91,15),ylim=(-.02,.56),xlim=(0,90),xlabel="Analyzer rotation (degrees)",
    title="Chance of one in the selected mode")
a.yaxis.set_major_formatter(PercentFormatter(1,0))
a.legend(frameon=False,fontsize=10)
rows=read('resolved-probs')
for j,c in [(1,blue),(2,orange)]:
    data=[r for r in rows if int(r['shift'])==j and r['deg']=='45']
    vals=np.array([float(r['prob']) for r in data])
    x=np.arange(len(data))+.16*(2*j-3)
    b.bar(x,vals,width=.32,color=c,label=f"{j} step"+("s" if j>1 else ""))
    for xi,v in zip(x,vals):
        if v>1.e-6:b.text(xi,v+.012,f"{v:.1%}",ha='center',fontsize=9)
b.set(xticks=range(5),ylim=(0,.58),xlabel="Number recorded in one trial",title="All counts at 45°")
b.yaxis.set_major_formatter(PercentFormatter(1,0))
b.legend(frameon=False,fontsize=10)
fig.tight_layout(w_pad=2.4)
fig.savefig(ROOT/"resolved.png",dpi=180)
