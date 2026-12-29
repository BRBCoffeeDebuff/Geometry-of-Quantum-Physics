"""40U. A periodic nonlinear junction and the phases that produce the effect."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,ROOT,orange,green,blue,ink,gray


def draw():
    style(plt)
    fig,(a,b)=plt.subplots(1,2,figsize=(12,4.7),layout="constrained")
    rows=read("octaves-curve")
    E=[float(v["E"]) for v in rows]
    for key,label,col,ls in [("multiple","Infinite ladder",green,"-"),
                             ("finite","Five resonances",orange,"--")]:
        a.semilogx(E,[100*float(v[key]) for v in rows],base=2,color=col,lw=2.6,ls=ls,label=label)
    for row in read("octaves-data")[:3]:
        x,y=float(row["center"]),100*float(row["multiple"])
        a.scatter(x,y,color=green,zorder=4)
        a.text(x*(.89 if 1<x<2 else 1),y+(1.7 if 1<x<2 else -2.5),f"{y:.2f}%",color=green,ha="center",fontsize=10)
    a.set_xticks([.5,1,2**.5,2,4],labels=["½","1","√2","2","4"])
    a.set(xlabel="Total frequency in reference units",ylabel="Multiple excitations (%)",
          xlim=(.5,4),ylim=(74,101))
    a.set_title("Doubling repeats the answer",loc="left",color=ink,pad=12)
    a.legend(loc="lower center",frameon=False)
    phase=read("octaves-phase")
    r=np.array([float(v["share"]) for v in phase])
    b.axhline(0,color=gray,alpha=.5,lw=1)
    for key,c,label in [("real",blue,"Real part"),("imag",orange,"Imaginary part")]:
        b.plot(r,[float(v[key]) for v in phase],lw=1.7,color=c,label=label)
    b.set(xlabel="Particle fraction at total frequency 1",ylabel="Component of the phase factor",
          xlim=(0,1),ylim=(-1.15,1.52))
    b.set_title("One excitation requires a common phase",loc="left",color=ink,pad=12)
    b.legend(ncol=2,frameon=False,loc="upper center")
    fig.savefig(ROOT/"octaves.png",dpi=180)
    plt.close(fig)


if __name__=="__main__":
    draw()
