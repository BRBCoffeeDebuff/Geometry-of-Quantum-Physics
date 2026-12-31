"""Recovery from small banks and a deliberately concentrated coupling."""
import numpy as np
from common import read,ROOT,style,blue,orange,green,gray
import matplotlib.pyplot as plt


def main():
    style(plt)
    fig,(a,b)=plt.subplots(1,2,figsize=(11.9,4.55),layout="constrained")
    for kind,col,label in (("blocked",green,"One per element"),("extra",blue,"Extra state available")):
        rows=[r for r in read("array-data") if r["kind"]==kind and r["r"]=="3"]
        m=np.array([int(d["M"]) for d in rows])
        p=np.array([float(d["final"]) for d in rows])
        a.plot(m[:6],100*p[:6],"o-",color=col,lw=2,label=label)
        b.loglog(m[1:],1-p[1:],"o-",color=col,lw=2,label=label)
    rows=[r for r in read("array-control") if r["kind"]=="concentrated"]
    a.plot([int(d["M"]) for d in rows],[float(d["final"])*100 for d in rows],
           "s--",ms=4,color=orange,label="Only one element coupled")
    a.axhline(75,color=gray,ls=":",lw=1.5)
    a.text(3,68,"Direct limit without a bank",color=gray,fontsize=10)
    a.set_xscale("log",base=2)
    a.set_xticks(m[:6],labels=m[:6])
    a.set(xlabel="Elements in the bank",ylabel="Exact pair recovered (%)",ylim=(-4,107))
    a.set_title("A distributed memory can beat the direct limit",loc="left",weight="bold",fontsize=12)
    a.legend(frameon=False,fontsize=9,loc="center right",bbox_to_anchor=(1,.46))
    bound=read("array-bound")
    b.loglog([int(d["M"]) for d in bound],[1-float(d["guarantee"]) for d in bound],
             "s--",color=gray,ms=4,label="General upper bound")
    b.set(xlabel="Elements in the bank",ylabel="Probability of missing the pair",ylim=(2e-8,2))
    b.set_title("The worst-case guarantee is much looser",loc="left",weight="bold",fontsize=12)
    b.legend(frameon=False,fontsize=9,loc="lower left")
    for ax in (a,b):
        ax.grid(axis="y",alpha=.16)
    fig.savefig(ROOT/"array.png",dpi=180)
    plt.close(fig)


if __name__=="__main__":
    main()
