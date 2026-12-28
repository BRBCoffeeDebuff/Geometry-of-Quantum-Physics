"""29Y. At partial exchange, an extra battery level need not help the clock."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,blue,green,orange,gray,ink
from ladder import frontier
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,5.1),gridspec_kw={"width_ratios":[1.12,1]})
fig.subplots_adjust(left=.079,right=.96,top=.68,bottom=.214,wspace=.3)
fig.text(.032,.91,"A wider energy range can leave timing unchanged",weight="bold",fontsize=17)
fig.text(.032,.836,"The pulse changes frequency on 40% of frequency tests. How well could any closed device return the two arrival states?",color=gray)
a.set_title("Best possible return",loc="left",weight="bold",fontsize=12,pad=12)
x=np.arange(1,13)
y=np.array([100*frontier(int(n),.4)[1] for n in x])
a.set_yscale("log")
a.set_xticks([1,2,3,4,5,6,7,8,9,10,11,12])
a.set_yticks([.2,.5,1,2,5,10,20],["0.2","0.5","1","2","5","10","20"])
a.set_ylim(.1,40)
a.minorticks_off()
a.plot(x,y,"o-",color=blue,lw=2.2,ms=5)
a.plot(x[3:5],y[3:5],"o-",color=orange,lw=3,ms=7)
a.annotate("Both 1.456%",xy=(4.5,y[3]),xytext=(5.4,6),weight="bold",color=orange,
           arrowprops=dict(arrowstyle="->",color=orange))
a.set_xlabel("Energy range in whole gaps",labelpad=7)
a.set_ylabel("Minimum wrong-time rate (%)")
a.grid(axis="y",alpha=.16)
b.set_title("One optimal four-gap reference",loc="left",weight="bold",fontsize=12,pad=12)
w=[float(r["w"]) for r in read("ladder-designs") if r["N"]=="4" and float(r["f"])==.4]
bars=b.bar(range(5),np.array(w)*100,width=.62,color=green)
b.bar_label(bars,fmt="%.1f%%",padding=4,fontsize=10)
b.set_ylabel("Probability of initial energy (%)")
b.set_xlabel("Energy above the lowest level in gaps",labelpad=7)
b.set_ylim(0,48)
b.set_xticks(range(5))
fig.text(.033,.03,"Opposite frequency shifts can leave the same final energy when the initial energies differ by two gaps. That is why alternating levels matter.",fontsize=9.8,color=gray)
fig.savefig(ROOT/"ladder.png",dpi=180)
