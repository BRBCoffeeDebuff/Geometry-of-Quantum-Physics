import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,orange,green,gray
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(10,3.8),layout="constrained")
D=[r for r in read("silentbudget-data") if r["res"]=="512" and r["kind"]=="weak"]
v=lambda k:[float(r[k]) for r in D]
a.loglog(v("n"),v("rate0"),"o-",ms=4,label="Initial rate",color=orange)
a.loglog(v("n"),v("energy"),"o-",ms=4,label="Integrated energy",color=blue)
a.set_ylabel("Value in normalized units")
a.set_xlabel("Internal cycles")
a.legend(fontsize=8,frameon=False)
D=read("silentbudget-scale")
for key,col,label in [("bound4",orange,"First bin 1/16"),("bound8",green,"First bin 1/256"),
                      ("bound32",blue,"First bin 2⁻³²"),("TV_leading",gray,"Leading contrast")]:
    b.loglog(v("n"),v(key),"-" if key!="TV_leading" else "--",color=col,label=label)
b.set_xlabel("Internal cycles, analytic extrapolation")
b.set_ylabel("Bound or contrast per launch")
b.legend(frameon=False,fontsize=8)
for ax in (a,b):
    ax.grid(alpha=.15)
fig.suptitle("An energy check can replace a fast calibration, but resolution still matters",fontsize=12)
fig.savefig(ROOT/"silentbudget.png",dpi=155)
