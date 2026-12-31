"""Finite workspace and a colour-blind site detector that still reveals color."""
from common import ROOT,read,style,green,blue,orange,gray
import matplotlib.pyplot as plt
import numpy as np


def main():
    style(plt)
    fig,(a,b)=plt.subplots(1,2,figsize=(11.7,4.6),layout="constrained")
    for name,label,c in (("site","Sites only",green),("half","Partial tone mark",blue),
                         ("color","Sites and tones",orange)):
        rows=[r for r in read("decode-data") if r["kind"]==name]
        a.plot([int(r["d"]) for r in rows],[float(r["match"])*100 for r in rows],
               marker="o",label=label,color=c,lw=2)
    a.set(xlabel="Available auxiliary states after a successful write",
          ylabel="Best phase-sensitive match (%)",ylim=(0,106),xticks=range(1,9))
    a.legend(loc="upper left",frameon=False,fontsize=10)
    a.set_title("Space helps when the record is harmless",loc="left",weight="bold",fontsize=12)
    rows=[r for r in read("decode-spatial") if r["d"]=="8"]
    for j,(label,col) in enumerate((("Energy transferred",blue),("Phase-sensitive match",green))):
        x=np.arange(3)+.17*(2*j-1)
        y=[100*float(r[("transfer","match")[j]]) for r in rows]
        b.bar(x,y,width=.33,color=col,label=label)
        for t,h in zip(x,y):
            b.text(t,h+2,f"{h:.1f}%",ha="center",fontsize=10,color=col)
    b.set_xticks(range(3),["Equal","Unequal","Disjoint"])
    b.set(xlabel="Distributions of sites for the two tones",ylim=(0,127),ylabel="Success with all eight states (%)")
    b.set_yticks(range(0,101,20))
    b.legend(loc="upper center",ncols=2,frameon=False,fontsize=9)
    b.set_title("A site can give away a tone",loc="left",weight="bold",fontsize=12)
    for ax in (a,b):
        ax.grid(axis="y",alpha=.13)
    fig.savefig(ROOT/"decode.png",dpi=180)
    plt.close(fig)


if __name__=="__main__":
    main()
