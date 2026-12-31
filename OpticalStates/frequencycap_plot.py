import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,orange,green
style(plt)
D=[r for r in read("frequencycap-data") if r["q"]=="0.5" and r["res"]=="512"]
fig,(a,b)=plt.subplots(1,2,figsize=(9.6,3.9),layout="constrained")
for flag,col,label in [(True,blue,"Capped frequency"),(False,orange,"Fixed modulation depth")]:
    d=[r for r in D if (float(r["depth"])!=.2)==flag]
    v=lambda k:[float(r[k]) for r in d]
    a.loglog(v("cycles"),v("omega"),"o-",color=col,label=label,ms=4)
    b.loglog(v("miss"),v("TV"),"o-",color=col,ms=4)
a.set_xlabel("Modulation cycles")
a.set_ylabel("RMS angular frequency")
a.legend(fontsize=8.5,frameon=False)
b.set_xlabel("Mean intact-test miss per launch")
b.set_ylabel("Timing discrepancy")
b.text(.08,.83,"Fixed depth",color=orange,transform=b.transAxes,fontsize=9)
b.text(.38,.23,"Capped frequency",color=blue,transform=b.transAxes,fontsize=9)
for ax in (a,b):
    ax.grid(alpha=.15)
fig.suptitle("A frequency budget limits how much timing information can hide",fontsize=13)
fig.savefig(ROOT/"frequencycap.png",dpi=155)
