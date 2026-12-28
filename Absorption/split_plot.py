"""30F. A clock preparation, and the gap left for all possible improvements."""
from common import ROOT,read,style,blue,green,orange,ink
from split_cert import witness
import numpy as np
import matplotlib.pyplot as plt

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.2,4.55))
p,_=witness()
p=np.array(p)/sum(p)
x=np.linspace(0,.75,len(p))
a.vlines(x[1:-1],0,100*p[1:-1],lw=1.2,color=blue)
a.scatter([0,.75],[.40,.40],color=orange,s=65,marker="^")
a.text(.375,.454,"Each endpoint holds 26.36%",ha="center",color=orange)
a.text(.375,.416,"(above the displayed range)",ha="center",fontsize=9,color=orange)
a.set(xlim=(-.03,.78),ylim=(-.005,.5),xlabel="Clock energy in bandwidth units",
      xticks=[0,.125,.25,.375,.50,.625,.75],ylabel="Weight at each level (%)")
a.set_title("The 257-level preparation",loc="left",fontweight="bold",pad=14)
g=read("split-data")
steps=[int(t["subdivision"]) for t in g]
gap=[float(t["gap_ceiling"])*1.e6 for t in g]
b.semilogx(steps,gap,color=green,marker="o",lw=2.3,ms=7)
b.set(xticks=steps,xticklabels=steps,ylim=(0,80),xlabel="Checks per interval of clock energy",
      ylabel="Possible extra correct reports per million")
b.annotate("Fewer than 10",xy=(256,gap[-1]),xytext=(16,35),color=green,ha="center",
           arrowprops=dict(arrowstyle="->",color=green))
b.set_title("Room for a better clock",loc="left",fontweight="bold",pad=14)
fig.subplots_adjust(wspace=.30,left=.072,bottom=.17,top=.85,right=.98)
fig.savefig(ROOT/"split.png",dpi=180)
