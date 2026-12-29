"""Spectra and filter cost at a fixed target delay and equal mean energy."""
import numpy as np
from common import ROOT,read,style,blue,green,gray,orange,ink
import matplotlib.pyplot as plt


def main():
    style(plt)
    fig,(a,b)=plt.subplots(1,2,figsize=(11.7,4.4),layout="constrained")
    rows=read("shape-bands")
    w=np.array([float(r['omega']) for r in rows])
    for key,label,c in (("signal","Exact copy",blue),("intensity","Shaped reference, degree 256",green)):
        a.plot(w,[float(r[key]) for r in rows],lw=2.3,label=label,color=c)
    a.set(xlim=(0,5),ylim=(0,.72),xlabel="Angular frequency",ylabel="Energy per unit frequency")
    a.set_title("Where the reference energy goes",loc="left",weight="bold")
    a.legend(frameon=False,fontsize=10,loc="upper right")
    rows=read("shape-filter")
    degrees=[int(r["degree"]) for r in rows]
    b.set_xscale("log",base=2)
    b.plot(degrees,[100*float(r['accept']) for r in rows],"o-",lw=2.3,color=green,label="Causal filter")
    for r in read("shape-data"):
        if r["budget"]=="1" and r["t"]=="1":
            copy=r["kind"]=="copy"
            b.axhline(100*float(r["accept"]),ls="--",lw=1.5,color=blue if copy else orange,
                      label="Exact copy" if copy else "Passive limit")
    b.set_xticks(degrees,labels=degrees)
    b.set(xlabel="Polynomial degree in quarter-unit delays",ylabel="Shifted pulses accepted (%)",ylim=(58.25,60))
    b.set_title("A short filter can do worse",loc="left",weight="bold")
    b.legend(frameon=False,loc="upper right",fontsize=10)
    for ax in (a,b):
        ax.grid(axis="y",alpha=.16)
    fig.savefig(ROOT/"shape.png",dpi=180)
    plt.close(fig)


if __name__=="__main__":
    main()
