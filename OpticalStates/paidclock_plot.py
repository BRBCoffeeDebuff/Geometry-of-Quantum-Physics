import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,blue,orange
style(plt)
R=[r for r in read("paidclock-data") if r["law"]=="exp" and r["n"]=="12"]
fig,(a,b)=plt.subplots(1,2,figsize=(9.65,3.7),layout="constrained")
for ax,k,col,title in [(a,"two",blue,"Fixed receipt"),(b,"lottery",orange,"Split between two possible receipts")]:
    row=next(r for r in R if r["model"]==k)
    p=[1-float(row["report"])]+[float(row["on_"+x]) for x in ("one","two","three")]
    ax.bar(np.arange(4),p,color=col,width=.61)
    ax.set_xticks(np.arange(4),["Silence","1 unit","2 units","3 units"])
    ax.set_title(title,fontsize=11)
    ax.set_ylim(0,.75)
    for i,v in enumerate(p):
        if v>.01:
            ax.text(i,v+.022,f"{v:.3f}",ha="center",fontsize=10)
a.set_ylabel("Probability per launch")
fig.suptitle("Same clock, same energy spectrum, same mean gain",fontsize=13)
fig.savefig(ROOT/"paidclock.png",dpi=155)
