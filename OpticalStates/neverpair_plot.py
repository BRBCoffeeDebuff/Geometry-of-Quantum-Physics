import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
from common import read,ROOT,style,blue,orange,green,gray

style(plt)
fig,(ax,bx)=plt.subplots(1,2,figsize=(10.8,4.3),layout="constrained")
a=read("neverpair-data")
for j,(tag,color) in enumerate([("real",blue),("complex",orange)]):
    r=[x for x in a if x["basis"]==tag and int(x["r"])>0]
    x=np.array([float(t["r"]) for t in r])+(2*j-1)*.085
    ax.scatter(x,[float(t["one"]) for t in r],s=32,alpha=.68,color=color,label=tag.capitalize()+" projections")
k=np.arange(1,5)
ax.hlines(k/(k+1),k-.3,k+.3,color=green,linewidth=2.3,label="Sharp maximum")
ax.set(xlim=(.5,4.5),ylim=(0,.87),xticks=k,xlabel="Active modes",ylabel="Probability of one",title="No multiple events allowed")
ax.legend(frameon=False,ncol=1,loc="lower right",fontsize=9)
ax.yaxis.set_major_formatter(PercentFormatter(1))
x=np.linspace(0,1,240)
bx.fill_between(x,0,x/2,color=green,alpha=.1)
bx.plot(x,x/2,color=green,lw=2.2,label="Local maximum")
bx.plot(x,x,color=gray,ls="--",lw=1.7,label="Selected orbital")
for angle,color in [(45,blue),(15,orange)]:
    r=[t for t in read("neverpair-coherence") if float(t["angle"])==angle and
       float(t["phase"])==0 and float(t["p"])>0]
    bx.scatter([float(t["beta_sq"]) for t in r],[float(t["single"]) for t in r],
               s=33,color=color,label=str(angle)+"° mixing",zorder=4)
bx.set(xlim=(0,1.04),ylim=(0,1.04),xlabel=r"Remaining fraction $1-|\langle b\rangle|^2/\langle n\rangle$",
       title="A phase reference tightens the test")
bx.legend(frameon=False,fontsize=9,loc="upper left")
bx.yaxis.set_major_formatter(PercentFormatter(1))
fig.savefig(ROOT/"neverpair.png",dpi=180)
