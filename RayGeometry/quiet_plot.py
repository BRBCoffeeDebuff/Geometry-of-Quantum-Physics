"""A finite null ambiguity and a continuous pulse law."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,green,gray,orange,ink
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,4.8))
fig.subplots_adjust(left=.08,right=.976,top=.78,bottom=.17,wspace=.3)
fig.text(.05,.92,"What can be learned from silence?",fontsize=17,weight="bold")
a.set_title("Different energy readings pass both checks",loc="left",fontsize=12,pad=14)
rows=read("quiet-bins")[:7]
n=np.arange(len(rows))
a.bar(n-.18,[float(r["ordinary"]) for r in rows],.35,color=blue,label="Poisson")
a.bar(n+.18,[float(r["alternative"]) for r in rows],.35,color=orange,label="Alternative")
a.set(xlabel="Released energy in one-mode units",ylabel="Probability",xticks=n,ylim=(0,.44))
a.legend(loc="upper right",fontsize=10,frameon=False)
b.set_title("How much does a silent filter transmit?",loc="left",fontsize=12,pad=14)
rows=read("quiet-data")
T=[float(r["T"]) for r in rows]
b.plot(T,[float(r["mean"]) for r in rows],color=blue,lw=2.2,label="Poisson")
b.plot(T,[float(r["mean_alt"]) for r in rows],color=orange,lw=2.2,label="Alternative")
b.scatter([1,.5],[2,1],zorder=3,c=ink,s=43)
b.annotate("Same at ½ and 1",xy=(.5,1),xytext=(.12,1.51),color=ink,arrowprops=dict(arrowstyle="->",color=ink))
b.axvline(.1,color=gray,ls=":",lw=1.5)
b.text(.118,.76,"Held out",color=gray,fontsize=10)
b.set(xlabel="Power transmission",ylabel="Mean energy after silence",xlim=(0,1.03),ylim=(0,2.12))
b.legend(loc="lower right",frameon=False,fontsize=10)
b.grid(axis="y",alpha=.15)
fig.savefig(ROOT/"quiet.png",dpi=180)
