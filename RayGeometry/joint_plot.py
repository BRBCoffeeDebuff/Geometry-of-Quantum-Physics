"""Where the joint test gains information."""
import numpy as np
from common import ROOT,read,style,blue,green,gray,orange
import matplotlib.pyplot as plt


def main():
    style(plt)
    fig,(a,b)=plt.subplots(1,2,figsize=(11.6,4.6),layout="constrained")
    u=np.linspace(0,1,601)
    for s,c in ((2,blue),(4,orange)):
        v=np.cos(s*u/2)*np.cos(s*(1-u)/2)
        avg=np.trapezoid(6*u*(1-u)*v,u)
        a.plot(u,v,c=c,lw=2.4,label="Total energy "+str(s))
        a.axhline(avg,c=c,lw=1.2,ls="--")
    a.set(xlabel="Fraction of the pair energy in one photon",
          ylabel="Bright amplitude after removing common phase",ylim=(-.51,.89))
    a.set_title("Same total, different amplitudes",loc="left",weight="bold")
    a.legend(loc="upper right",ncols=2,fontsize=9.5,frameon=False)
    a.text(.5,-.43,"Dashed lines show weighted means",ha="center",color=gray,fontsize=10)
    rows=[r for r in read("joint-sector") if r["t"]=="1" and int(r["n"])<9]
    n=np.arange(len(rows))
    gain=[10000*max(0.,float(r["gain"])) for r in rows]
    b.bar(n,gain,color=green,width=.72)
    b.set_xticks(n)
    b.set(xlabel="Total photons in both inputs",ylabel="Fewer false matches per 10,000 shifts",ylim=(0,20))
    b.set_title("Where the improvement comes from",loc="left",weight="bold")
    for j in (2,3,4,5,6):
        b.text(j,gain[j]+.45,f"{gain[j]:.1f}",ha="center",color=green,fontsize=10)
    b.text(.5,2,"No gain",ha="center",color=gray,fontsize=10)
    for ax in (a,b):
        ax.grid(axis="y",alpha=.14)
    fig.savefig(ROOT/"joint.png",dpi=180)
    plt.close(fig)


if __name__=="__main__":
    main()
