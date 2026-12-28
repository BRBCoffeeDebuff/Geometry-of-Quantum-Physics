"""30J. Compare a fixed input clock with an upper bound for all initial laws."""
from common import ROOT,read,style,ink,blue,green,orange,gray
import matplotlib.pyplot as plt
import numpy as np

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12,4.85))
g=[z for z in read("room-data") if z["law"]=="uniform" and z["levels"]=="16"]
g.sort(key=lambda z:float(z["D"]))
for i,(key,col,lab) in enumerate([("one",orange,"One"),("two",blue,"Two"),("free",green,"All")]):
    a.bar(np.arange(len(g))+(i-1)*.25,[float(z[key]) for z in g],.25,color=col,label=lab)
a.legend(ncol=3,loc="upper right",frameon=False,fontsize=10,title="Directions per label",title_fontsize=10)
a.set(xticks=np.arange(len(g)),xticklabels=[z["D"] for z in g],xlabel="Dispersion range D",
      ylabel="Best mean score",ylim=(0,.95))
a.set_title("One clock with 16 energies",loc="left",fontweight="bold",pad=13)
q=read("room-scale")[3:]
u=np.array([int(z["D"]) for z in q])
for key,col,name in (("cap_one",orange,"Upper bound with one per label"),
                     ("floor",green,"One design with growing memory")):
    b.plot(u,[float(z[key]) for z in q],"o-",color=col,ms=5,lw=2,label=name)
b.set_xscale("log",base=2)
b.set(xticks=u[::2],xticklabels=[f"{v:,}" for v in u[::2]],
      ylabel="Mean score bound",xlabel="Dispersion range D",ylim=(0,.46))
b.legend(loc="upper right",fontsize=10,frameon=False)
b.axvline(8192,ymax=.54,ls=":",color=gray,lw=1)
b.text(8192,.245,"Planned test",ha="center",color=gray,backgroundcolor="white")
b.set_title("The same initial energy budget",loc="left",fontweight="bold",pad=13)
fig.subplots_adjust(wspace=.25,left=.07,right=.975,bottom=.17,top=.86)
fig.savefig(ROOT/"room.png",dpi=180)
