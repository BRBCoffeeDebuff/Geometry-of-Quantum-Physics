import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,orange,green

style(plt)
D=[r for r in read("biasedjump-data") if r["p"]=="0.7" and float(r["C"])>0]
v=lambda name:[float(r[name]) for r in D]
x=[1-c for c in v("C")]
fig, (a,b)=plt.subplots(1,2,figsize=(9.4,3.85),layout="constrained")
a.plot(x,v("share"),color=blue,lw=2,label="Share if still unresolved")
a.plot(x,v("pole1"),color=green,lw=2,label="Certain of path 1")
a.plot(x,v("pole0"),color=orange,lw=2,label="Certain of path 0")
a.set_title("What the tailored meter reports")
a.set_ylabel("Share or probability")
a.legend(loc="lower center",bbox_to_anchor=(.5,1.01),fontsize=8,ncol=1,frameon=False)
a.set_title("")
b.plot(x,v("fixed"),color=orange,label="Fixed reveal meter",lw=2)
b.plot(x,v("minimum"),color=green,label="Tailored meter",lw=2)
b.legend(fontsize=9,frameon=False)
b.set_ylabel("Expected squared movement")
for ax in (a,b):
    ax.set_xlabel("Fraction of interference lost")
    ax.grid(alpha=.18)
    ax.axvline(1-(3/7)**.5,ls=":",c="gray")
fig.suptitle("At 70/30 the first conclusive reports all favor the brighter path",fontsize=13)
fig.savefig(ROOT/"biasedjump.png",dpi=155)
