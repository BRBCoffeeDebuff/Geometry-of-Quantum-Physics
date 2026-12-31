import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import PercentFormatter
from scipy.special import eval_genlaguerre
from common import read,style,ROOT,blue,green,orange,gray

style(plt)
fig,(ax,bx)=plt.subplots(1,2,figsize=(11,4.05),layout="constrained")
x=np.linspace(0,15,700)
for n,c in zip([1,2,3],[blue,green,orange]):
    ax.plot(x,np.sqrt(x/n)*np.exp(-x/2)*eval_genlaguerre(n-1,1,x),lw=2.1,label="Order "+str(n),c=c)
ax.axhline(0,color=gray,lw=.6)
ax.set(xlim=(0,15),xlabel=r"Frequency $2\tau k$",ylabel="Signed amplitude",title="One quantum, different wave shapes")
ax.legend(frameon=False,loc="upper right",fontsize=10)
r=read("whichwave-data")
x=np.arange(len(r))
for i,(k,c,label) in enumerate([("one_pair",blue,"One replacement"),("all_slater",green,"Any free preparation")]):
    bx.bar(x+.19*(2*i-1),[float(t[k]) for t in r],width=.36,color=c,label=label)
bx.set(xticks=x,xticklabels=[t["order"] for t in r],ylim=(0,1.05),xlabel="Shape order",ylabel="Best squared overlap",title="How close can free fermions get?")
bx.yaxis.set_major_formatter(PercentFormatter(1))
bx.legend(frameon=False,fontsize=10)
fig.savefig(ROOT/"whichwave.png",dpi=180)
