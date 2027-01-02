import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,orange,green

style(plt)
D=[r for r in read("labelaudit-data") if r["declare"]=="0.5" and r["m"]=="3" and r["position"]=="0"]
get=lambda name:[float(r[name]) for r in D]
fig,(a,b)=plt.subplots(1,2,figsize=(9.5,3.9),layout="constrained")
x=get("accuracy")
a.plot(x,get("Q_min"),lw=2.4,color=blue)
a.axvline(1/3,ls=":",color="gray")
a.scatter([.99],[get('Q_min')[x.index(.99)]],s=36,color=orange,zorder=3)
a.set_ylabel("Minimum squared movement")
a.set_title("A guess at chance tells us little")
b.fill_between(x,get("D_lower"),get("D_upper"),color=green,alpha=.19)
b.plot(x,get("D_lower"),color=green)
b.plot(x,get("D_upper"),color=green)
b.axhline(1/3,ls="--",color=orange)
b.text(.08,.36,"Half interference",fontsize=10,color=orange)
b.set_ylabel("Full recombination loss")
b.set_title("Allowed range at the same price")
for ax in (a,b):
    ax.set_xlabel("Accuracy when a path is declared")
    ax.grid(alpha=.16)
fig.suptitle("Three paths, a declaration half the time and 1% error on idle reports",fontsize=13)
fig.savefig(ROOT/"labelaudit.png",dpi=155)
