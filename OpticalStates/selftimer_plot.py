import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,orange,green
style(plt)
D=[r for r in read("selftimer-data") if r["res"]=="512" and r["gamma"]=="1"]
fig,(a,b)=plt.subplots(1,2,figsize=(9.8,3.75),layout="constrained")
for k,col,lab in [("directed",blue,"One-way coupling"),("missing",green,"No compensation"),("hot",orange,"Growing energy")]:
    d=[r for r in D if r["kind"]==k]
    v=lambda key:[float(r[key]) for r in d]
    a.loglog(v("n"),v("miss"),"o-",color=col,label=lab,ms=4)
    b.loglog(v("miss"),v("TV"),"o-",color=col,ms=4)
a.set_ylabel("Mean miss per launch")
a.set_xlabel("Internal beat cycles")
a.legend(frameon=False,fontsize=8)
b.set_xlabel("Mean miss per launch")
b.set_ylabel("Timing discrepancy")
b.text(.06,.83,"Growing energy",transform=b.transAxes,color=orange,fontsize=9)
b.text(.14,.08,"One-way",transform=b.transAxes,color=blue,fontsize=9)
b.text(.64,.29,"Uncompensated",transform=b.transAxes,color=green,fontsize=8)
for ax in (a,b):
    ax.grid(alpha=.15)
fig.suptitle("Two internal levels can hide a timing pattern without a programmed drive",fontsize=12)
fig.savefig(ROOT/"selftimer.png",dpi=155)
