"""Whole strings versus single records."""
from common import ROOT,read,style,blue,orange,green,gray
import numpy as np
import matplotlib.pyplot as plt

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.5))
g=read("sequence-data")
orders=["0000","0011","0101"]
rows=[next(t for t in g if t["N"]=="1" and t["order"]=="p"+code) for code in orders]
x=np.arange(3)
for mode,offset,c,label in (("correct",-.18,blue,"Immediate"),("block",.18,green,"Deferred")):
    bars=a.bar(x+offset,[float(t[mode]) for t in rows],.34,label=label,color=c)
    a.bar_label(bars,fmt="%.3f",fontsize=10,padding=3)
a.set(xticks=x,xticklabels=("LLLL","LLHH","LHLH"),ylim=(0,.51),xlabel="Four meter payments (low or high)",
      ylabel="Best probability of a correct full record")
a.legend(ncols=2,loc="upper left",frameon=False)
a.set_title("Two clock levels",loc="left",fontweight="bold",pad=12)
s=[t for t in g if t["N"]=="3" and t["order"]=="p"+"010101"[:int(t["k"])]]
for tag,c,marker,label in [("no_errors",orange,"s","Error-free"),
                            ("correct",blue,"o","Immediate"),
                            ("block",green,"^","Deferred")]:
    b.plot(range(1,7),[float(t[tag]) for t in s],color=c,marker=marker,lw=2,label=label)
b.set(xticks=range(1,7),xlabel="Pulses with alternating payments",ylim=(-.03,1))
b.set_title("Four clock levels",loc="left",fontweight="bold",pad=12)
b.legend(frameon=False,loc="lower right",bbox_to_anchor=(1,.05),fontsize=8.5,handlelength=1)
fig.subplots_adjust(wspace=.19,left=.075,bottom=.17,top=.86,right=.98)
fig.savefig(ROOT/"sequence.png",dpi=180)
