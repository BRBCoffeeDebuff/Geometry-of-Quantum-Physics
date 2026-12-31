"""29W. The timing distribution and the terminal success fraction are different demands."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,style,read,blue,green,gray,orange,ink
style(plt)
data=read("survival-data")
reuse=read("survival-reuse")
fig,(a,b)=plt.subplots(1,2,figsize=(11.7,5.18))
fig.subplots_adjust(left=.075,right=.969,top=.691,bottom=.207,wspace=.295)
fig.text(.032,.92,"A readable answer is easier than a lasting history",weight="bold",fontsize=17)
fig.text(.032,.84,"Each inspection asks whether the memory is still blank. The time available stays fixed as the number of checks grows.",color=gray)
a.set_title("Eight arrival times, same final success",loc="left",weight="bold",fontsize=12,pad=12)
for case,col,lab in (("full",orange,"Preserve first-report times"),
                     ("late",blue,"Report only at deadline"),("unread",green,"Wave only")):
    t=[r for r in data if r["n"]=="8" and r["variant"]==case]
    x=np.array([int(r["m"]) for r in t])
    a.plot(x,[float(r["angle"]) for r in t],"o-",color=col,label=lab,lw=2.1,ms=4.1)
a.set_ylabel("Least total rotation (radians)")
a.set_yscale("log")
a.set_yticks([1,1.5,3,6,12,20],["1","1.5","3","6","12","20"])
a.minorticks_off()
a.set_ylim(.78,28)
a.legend(frameon=False,loc="upper left",fontsize=9.8)
b.set_title("Two arrival times, one reusable pointer",loc="left",weight="bold",fontsize=12,pad=12)
b.axhline(100*float(reuse[0]["unchecked"]),color=blue,lw=2)
b.text(3370,65.8,"Read only at deadline",color=blue,ha="right",weight="bold",fontsize=10)
b.plot(x,[float(r["any_report"])*100 for r in reuse],"o-",color=orange,lw=2.1,ms=4.2)
b.annotate("9.43% at 16 checks",xy=(16,9.43),xytext=(27,29),fontsize=10,weight="bold",color=orange,
           arrowprops=dict(arrowstyle="->",color=orange))
b.set_ylim(-3,74)
b.set_ylabel("Any report by deadline (%)")
for ax in (a,b):
    ax.set_xscale("log",base=2)
    ax.set_xticks([1,4,16,64,256,1024,4096],["1","4","16","64","256","1024","4096"])
    ax.set_xlabel("Number of equally spaced checks",labelpad=6)
    ax.grid(axis="y",alpha=.13)
fig.text(.032,.033,"Left, both reporting devices reach 10.98% by time four. Right, the same coherent control is run to time one with or without intermediate reads.",fontsize=9.8,color=gray)
fig.savefig(ROOT/"survival.png",dpi=180)
