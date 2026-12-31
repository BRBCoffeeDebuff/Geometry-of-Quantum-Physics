import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,green,orange

style(plt)
D=[r for r in read("pricegap-data") if r["m"]=="8" and r["n"]=="4096" and r["C"]=="0"
   and float(r["t"])<=.5]
v=lambda k:[float(r[k]) for r in D]
fig,(a,b)=plt.subplots(1,2,figsize=(9.6,3.9),layout="constrained")
for key,label,c in [("old","Earlier bound",blue),("lower","Stronger bound",green)]:
    a.plot(v("W"),v(key),lw=2,c=c,label=label)
a.scatter(v("W"),v("upper"),facecolors="none",edgecolors=orange,s=37,label="Feasible meters",zorder=4)
a.set_ylabel("Mean squared change")
a.legend(frameon=False,fontsize=9)
b.plot(v("W"),v("width"),"o-",color=orange,lw=2,ms=4)
b.set_ylabel("Remaining price interval")
b.set_ylim(bottom=-.0005)
for ax in (a,b):
    ax.grid(alpha=.16)
    ax.set_xlabel("Unused probability allowance")
fig.suptitle("Eight paths with the full interference signal washed out",fontsize=14)
fig.savefig(ROOT/"pricegap.png",dpi=155)
