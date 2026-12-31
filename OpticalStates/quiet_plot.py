"""40Z. A sender changes direction while global detectability stays fixed."""
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np
from common import ROOT,style,read,ink,blue,green,gray,orange
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.35))
rows=read("quiet-curve")
def col(k):
    return np.array([float(r[k]) for r in rows])
for label,k,color,ls in [("Net arrival","positive",green,'-'),("Net departure","negative",blue,'-'),
                         ("No net change","zero",gray,'--'),("No local excitation","blank",orange,'-')]:
    a.plot(col("angle"),col(k),ls,color=color,label=label,lw=2.3)
a.set(xlabel="Rotation of both channel directions (degrees)",xticks=range(0,91,15),
      xlim=(0,90),ylim=(-.03,1.07),title="Same global signal, different receiver records")
a.yaxis.set_major_formatter(PercentFormatter(1,0))
a.legend(frameon=True,framealpha=.95,loc='upper center',fontsize=9)
a.scatter([45],[.25],color=orange,s=40,zorder=4)
x=np.linspace(.85,1,301)
for m,c,ls in [(2,blue,'--'),(3,green,'-'),(6,gray,':')]:
    A=2*x-1.02
    y=A-2*m*(1-x)*(1.02-x)/A
    b.plot(x,y,ls,lw=2.2,color=c,label=f"{m} ladders")
b.scatter([.99],[.958125],color=green,s=40)
b.annotate("95.81%",xy=(.99,.958125),xytext=(.95,.80),arrowprops={"arrowstyle":"->","color":green},color=green)
b.set(xlim=(.85,1),ylim=(.2,1.02),xlabel="Probability of leaving the reference",
      ylabel="Guaranteed squared overlap",title="Closeness to one transfer at cost 1.02")
b.yaxis.set_major_formatter(PercentFormatter(1,0))
b.xaxis.set_major_formatter(PercentFormatter(1,0))
b.legend(loc='lower right',frameon=False,fontsize=10)
fig.tight_layout(w_pad=2.25)
fig.savefig(ROOT/"quiet.png",dpi=180)
