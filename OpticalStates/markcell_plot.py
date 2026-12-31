import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,orange,green
style(plt)
R=read("markcell-data")
fig,(a,b)=plt.subplots(1,2,figsize=(9.3,3.65),layout="constrained")
for kind,col,label in [("directed",blue,"Two equal energies"),("blind",green,"Arm coupling off"),
                       ("split",orange,"Different energies")]:
    d=[r for r in R if r["model"]==kind and r["n"]=="16" and r["r"]=="64"]
    v=lambda k:[float(r[k]) for r in d]
    a.plot(v("payment"),v("score"),"o-",label=label,color=col)
    b.plot(v("payment"),v("mean_gain"),"o-",color=col)
a.legend(frameon=False,fontsize=8.8,loc="center right")
a.set_ylabel("Signed timing score")
b.set_ylabel("Mean energy in fresh cells")
for ax in (a,b):
    ax.grid(alpha=.15)
    ax.set_xlabel("Energy per recorded event")
fig.suptitle("The price of a mark can change without changing the timing law",fontsize=13)
fig.savefig(ROOT/"markcell.png",dpi=155)
