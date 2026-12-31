"""41B. The cost of measuring the charge transfer as a neutral wave."""
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np
from common import ROOT,style,read,blue,green,gray,ink,orange
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.2,4.35),gridspec_kw={'width_ratios':[1.25,1]})
data=read('wavecount-curve')
for w,col,label in [(0,blue,"Aligned"),(.5,green,"Rotated by 45°")]:
    rows=[r for r in data if float(r["eta"])==1 and float(r["w"])==w]
    a.semilogx([float(r["x"]) for r in rows],[float(r["one"]) for r in rows],color=col,lw=2.2,label=label)
best=read("wavecount-best")[0]
a.axhline(float(best['general']),ls="--",color=gray,label="All linear mode filters")
a.scatter([float(best["x"])],[float(best["one"])],color=ink,s=40)
a.annotate("64.19%",xy=(.421,.642),xytext=(1.25,.535),arrowprops={"arrowstyle":"->","color":ink})
a.set(xlim=(.001,10),ylim=(-.02,.73),title="Exactly one wave quantum at ideal efficiency",xlabel="Cutoff × twice the pulse width")
a.yaxis.set_major_formatter(PercentFormatter(1,0))
a.legend(loc="center left",frameon=False,fontsize=10)
rows=read("wavecount-data")
for i,(r,col,label) in enumerate([(rows[-4],blue,"Aligned"),(rows[-1],green,"Rotated by 45°")]):
    x=np.arange(3)+.185*(2*i-1)
    h=[float(r[k]) for k in ["blank","one","many"]]
    b.bar(x,h,color=col,width=.37,label=label)
    for j,t in zip(x,h):
        b.text(j,t+.013,f"{t:.1%}",ha="center",fontsize=9)
b.set(ylim=(0,.705),xticks=[0,1,2],xticklabels=["None","One","Two or more"],
      title="Proposed test at 80% efficiency",xlabel="Detected count at dimensionless cutoff 0.5")
b.legend(frameon=False,loc="upper center",ncol=2,fontsize=10)
b.yaxis.set_major_formatter(PercentFormatter(1,0))
fig.tight_layout(w_pad=2)
fig.savefig(ROOT/"wavecount.png",dpi=180)
