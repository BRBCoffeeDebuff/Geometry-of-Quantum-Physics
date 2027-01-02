import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,blue,orange,green
style(plt)
D=read("pairedshift-data")
fig,(a,b)=plt.subplots(1,2,figsize=(10,3.9),layout="constrained")
ticks=np.arange(0,7)
a.plot(ticks,ticks-3,"o-",ms=5,color=orange,label="Approaching pointer")
a.plot(ticks,ticks,"o-",ms=5,color=blue,label="Date pointer")
a.axhline(0,ls="--",color=green,lw=1)
a.axvspan(3,6.25,color=green,alpha=.065)
for t in [3,5]:
    a.annotate("",xy=(t,t-.1),xytext=(t,t-2.9),arrowprops=dict(arrowstyle="<->",color=green))
    a.text(t+.12,t-1.65,"3",color=green)
a.set_xlabel("Elapsed ticks")
a.set_ylabel("Position")
a.legend(frameon=False,fontsize=8.4,loc="upper left")
a.set_title("Date 3 remains readable",fontsize=11)
for c,col in [(.7,green),(.95,orange),(1.,blue)]:
    d=[r for r in D if r["kind"]=="exp" and r["q"]=="1" and float(r["requested"])==c]
    v=lambda key:np.array([float(r[key]) for r in d])
    b.semilogx(v("N"),v("all_launch"),"o-",color=col,ms=4,label=str(round(100*c))+"% correct")
    b.axhline(v("smooth_limit")[0],ls="--",color=col,lw=.9)
b.set_title("Approach to the lower limits",fontsize=11)
b.legend(fontsize=8,frameon=True,loc="center",bbox_to_anchor=(.54,.29),ncol=3,columnspacing=.9,handlelength=1.4)
b.set_ylabel("Mean phase per tick")
b.set_xlabel("Ticks per run")
b.grid(alpha=.15)
fig.suptitle("Two moving pointers can keep one fixed date",fontsize=13)
fig.savefig(ROOT/"pairedshift.png",dpi=155)
