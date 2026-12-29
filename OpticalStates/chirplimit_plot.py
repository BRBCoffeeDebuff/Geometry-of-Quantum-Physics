"""40R. Pure pair conversion with the same energy spectrum at every phase."""
from common import ROOT,style,read,blue,green,ink,orange,gray
import matplotlib.pyplot as plt
import numpy as np


def draw():
    style(plt)
    fig,(a,b)=plt.subplots(1,2,figsize=(11.8,4.7),layout="constrained")
    r=read("chirplimit-curve")
    t=[float(v["t"])/np.pi for v in r]
    for key,col,label,ls in [("product",blue,"Starts in one mode","-"),
                              ("two",orange,"Starts in two modes","--"),
                              ("upper_two",green,"Bound for either start",":")]:
        a.plot(t,[float(v[key]) for v in r],ls,color=col,label=label,lw=2.6)
    a.axhline(.5,color=gray,alpha=.45,lw=1)
    a.set(xlabel="Quadratic phase strength  /  π",ylabel="One-port purity",
          xlim=(0,16),ylim=(0,1.05),xticks=[0,4,8,12,16])
    a.legend(frameon=False,loc="upper right")
    a.set_title("Unchanged spectra can hide correlations",loc="left",color=ink,pad=11)
    r=read("chirplimit-lattice")
    s=[int(x["subdivision"]) for x in r]
    data=[1/float(x["exchange"]) for x in r]
    b.semilogx(s,data,base=2,marker="o",color=blue,lw=2.5)
    b.axhline(1/float(r[0]["limit"]),ls="--",color=green,lw=2)
    b.text(1.05,35,"Continuum   33.87",color=green)
    b.text(1.03,7.2,"Grid   1",color=blue)
    b.set(xlabel="Subdivisions per original grid step",ylabel="Effective modes  (inverse purity)",
          ylim=(0,39),xticks=[1,4,16,64,256],xticklabels=[1,4,16,64,256])
    b.set_title("A coarse grid misses the phase",loc="left",color=ink,pad=11)
    fig.savefig(ROOT/"chirplimit.png",dpi=180)
    plt.close(fig)


if __name__=="__main__":
    draw()
