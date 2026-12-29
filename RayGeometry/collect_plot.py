"""Matched depth schedule and constant rotation in the same source."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,ROOT,style,green,blue,orange,gray


def main():
    style(plt)
    data=read("collect-time")
    fig,(a,b)=plt.subplots(1,2,figsize=(11.7,4.5),layout="constrained")
    for name,c,label in (("sheet",green,"Common depth"),("flat",orange,"Constant rates")):
        q=[r for r in data if r["kind"]==name]
        t=np.array([float(r["t"]) for r in q])
        x=t*2/np.pi
        a.plot(x,[float(r["fast"]) for r in q],color=c,lw=2.5,label=label)
        b.plot(x,[float(r["both"]) for r in q],color=c,lw=2.5,label=label)
        b.plot(x,[float(r["hidden"]) for r in q],color=c,lw=1.8,ls="--")
    a.set_title("How fast the higher tone rotates",loc="left",weight="bold")
    a.set(xlabel="Fraction of the collection time",ylabel="Rotation rate in low-frequency units",
          xlim=(0,1),ylim=(-.06,1.95))
    a.legend(frameon=False,loc="upper right",fontsize=10)
    a.text(.02,.16,"Equal areas give equal final angles.\nThe low tone stays at rate 1.",color=gray,fontsize=10)
    b.set_title("What reaches the memory",loc="left",weight="bold")
    b.set(xlabel="Fraction of the collection time",ylabel="Probability",xlim=(0,1.22),ylim=(-.03,1.09))
    b.text(1.025,1,"100%",va="center",color=green)
    b.text(1.025,.786,"78.6%",va="center",color=orange)
    b.text(.04,.92,"Solid lines show both stored.\nDashes show the extra state.",color=gray,fontsize=10)
    for ax in (a,b):
        ax.set_xticks(np.linspace(0,1,5))
        ax.grid(axis="y",alpha=.14)
    fig.savefig(ROOT/"collect.png",dpi=180)
    plt.close(fig)


if __name__=="__main__":
    main()
