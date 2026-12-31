import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,style,blue,orange,green,gray,ROOT

style(plt)
fig,axes=plt.subplots(1,2,figsize=(11.4,4.1),layout="constrained")
r=read("closedmixer-time")
ax=axes[0]
for k,c,lab in [("forward",blue,"Forward loop"),("backward",orange,"Reverse loop")]:
    ax.plot([float(v["t"]) for v in r],[float(v[k]) for v in r],color=c,label=lab)
ax.set(title="Opposite loops, same total",xlabel="Time as a fraction of the pulse",ylabel="Plus-port fraction at this time",ylim=(-.04,1.18))
ax.legend(frameon=False,ncol=2,fontsize=9,loc="upper center")
ax=axes[1]
p=read("closedmixer-data")
r=[next(v for v in p if v["bins"]=="128" and v["case"]==t) for t in ("idle","phase","forward")]
for j,(k,c,lab) in enumerate([("port2",blue,"Path two"),("overlap",green,"Original pulse match")]):
    ax.bar([i+(j-.5)*.34 for i in range(3)],[float(v[k]) for v in r],width=.33,label=lab,color=c)
ax.set(title="All three end at the identity",xticks=range(3),xticklabels=["Idle","Phase ramp","Real rotation"],ylabel="Fraction of launches",ylim=(0,1.25))
ax.legend(frameon=False,ncol=2,fontsize=9,loc="upper center")
fig.savefig(ROOT/"closedmixer.png",dpi=180)
