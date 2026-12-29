"""Energy can arrive while the state cannot."""
import numpy as np
from common import read,ROOT,style,green,blue,orange,gray,ink
import matplotlib.pyplot as plt


def main():
    style(plt)
    fig,(a,b)=plt.subplots(1,2,figsize=(11.7,4.65),layout="constrained")
    left=[r for r in read("relay-invariants") if r["r"]=="3"]
    x=np.arange(2)
    a.bar(x,[float(r["initial"])*100 for r in left],width=.6,color=blue,label="Low tone moves first")
    a.bar(x,[100-float(r["initial"])*100 for r in left],width=.6,bottom=[float(r["initial"])*100 for r in left],
          color=green,label="High tone moves first")
    for j in range(2):
        y=float(left[j]["initial"])*100
        a.text(j,y/2,f"{y:.0f}%",ha="center",va="center",color="white",weight="bold")
        a.text(j,50+y/2,f"{100-y:.0f}%",ha="center",va="center",color="white",weight="bold")
    a.set_yticks(range(0,101,20))
    a.set_xticks(x,labels=["Starting state","Wanted state"])
    a.set(ylabel="Weight in each invariant subspace (%)",ylim=(0,124),xlim=(-.55,1.55))
    a.set_title("The exchange cannot change these weights",loc="left",weight="bold")
    a.legend(frameon=False,ncols=2,loc="upper center",fontsize=9)
    rows=read("relay-ratio")
    r=np.array([float(q["r"]) for q in rows])
    p=100*np.array([float(q["pair"]) for q in rows])
    b.plot(r,100+0*r,color=green,lw=2.5,label="All energy transferred")
    b.plot(r,p,color=orange,lw=2.5,label="Best exact pair match")
    b.fill_between(r,p,100,color=orange,alpha=.06)
    b.scatter([3],[75],s=40,color=orange,zorder=4)
    b.text(3.28,76,"75% at a 3 to 1 ratio",color=orange)
    b.legend(frameon=False,loc="lower left",fontsize=10)
    b.set(xlim=(1,10),ylim=(22,106),xlabel="Higher frequency divided by lower frequency",
          ylabel="Probability (%)")
    b.set_title("All the energy can still arrive",loc="left",weight="bold")
    b.grid(axis="y",alpha=.16)
    fig.savefig(ROOT/"relay.png",dpi=180)
    plt.close(fig)


if __name__=="__main__":
    main()
