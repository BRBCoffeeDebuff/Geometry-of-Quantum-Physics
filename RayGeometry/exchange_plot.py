"""An unequal exchange reveals the extra level."""
import numpy as np
from common import ROOT,read,style,blue,green,gray,orange
import matplotlib.pyplot as plt


def main():
    style(plt)
    fig,(a,b)=plt.subplots(1,2,figsize=(11.8,4.6),layout="constrained")
    data=read("exchange-curve")
    for c,lam,label in ((blue,"0","Ordinary"),(orange,"1","One extra level")):
        r=[x for x in data if x["lam"]==lam]
        a.plot([float(x["a_pi"]) for x in r],[float(x["two"]) for x in r],lw=2.3,c=c,label=label)
    a.axvline(.5,ls="--",c=gray,lw=1.2)
    a.scatter([.5,.5],[1,.00620776],color=[blue,orange],s=37,zorder=4)
    a.set(ylabel="Chance of storing both excitations",xlabel="Angle of the slower exchange, in units of π",
            xlim=(0,1),ylim=(-.04,1.08))
    a.set_title("One link runs three times faster",loc="left",weight="bold")
    a.legend(frameon=False,loc="upper right",fontsize=10)
    r=read("exchange-data")[4]
    v=[100*float(r[k]) for k in ("zero","one","two")]
    b.bar(range(3),v,color=orange,width=.57)
    b.set_xticks(range(3),["None","One","Both"])
    for j,p in enumerate(v):
        b.text(j,p+1.5,f"{p:.2f}%",color=orange,ha="center",fontsize=11)
    b.set_title("What the extended source stores at π/2",loc="left",weight="bold")
    b.set(ylabel="Share of trials (%)",xlabel="Excitations in the memory",ylim=(0,100))
    b.text(.94,.89,"Ordinary source stores\nboth on every trial",transform=b.transAxes,
            ha="right",color=blue)
    for ax in (a,b):
        ax.grid(axis="y",alpha=.14)
    fig.savefig(ROOT/"exchange.png",dpi=180)
    plt.close(fig)


if __name__=="__main__":
    main()
