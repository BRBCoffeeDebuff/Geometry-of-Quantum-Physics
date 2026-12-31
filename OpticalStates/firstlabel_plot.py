import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,green,orange

style(plt)
D=[r for r in read("firstlabel-data") if r["m"]=="3" and r["total"]=="0.5"]
get=lambda k:[float(r[k]) for r in D]
fig,(a,b)=plt.subplots(1,2,figsize=(9.5,3.8),layout="constrained")
for j,(col,c) in enumerate(zip(["Path 1","Path 2","Path 3"],[blue,green,orange])):
    a.bar([j+1,j+4,j+7,j+10],[1/24]*4,color=c,label=col,width=.75)
a.set_xticks(range(1,13))
a.set_xlabel("Tick of first declaration")
a.set_ylabel("Chance per launch")
a.set_ylim(0,.055)
a.legend(ncol=3,loc="upper center",fontsize=8,frameon=False)
for key,title,c in [("tick_tv","Full timing discrepancy",orange),("max_cdf","Largest cumulative discrepancy",blue),
                    ("idle_max","Largest idle audit error",green)]:
    b.loglog(get("n"),get(key),"o-",color=c,lw=2,label=title,ms=4)
b.set_xlabel("Ticks in the same observation time")
b.set_ylim(1.e-9,2)
b.grid(alpha=.2)
b.legend(loc="lower left",fontsize=8,frameon=False)
fig.suptitle("The exact tick can reveal the path even as the audit error shrinks",fontsize=13)
fig.savefig(ROOT/"firstlabel.png",dpi=155)
