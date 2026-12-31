"""40Q. Identical share spectra, different interiors. A cut on mean delay."""
from common import read,ROOT,style,ink,gray,orange,blue,green
import numpy as np
import matplotlib.pyplot as plt


def draw():
    style(plt)
    fig,(a,b)=plt.subplots(1,2,figsize=(12,4.8),layout="constrained")
    profiles=[r for r in read("sheettime-profile") if float(r["h"])==.5]
    x=np.array([float(r["x"]) for r in profiles])
    a.axvspan(0,1,color="#eae7de")
    a.axvline(.5,color=gray,lw=1,ls="--")
    for key,label,col,dash in [("whole","Same phase",green,"-"),("tagged","Hidden label",blue,"--"),
                              ("reversed","Opposite phases",orange,":")]:
        y=[float(r[key]) for r in profiles]
        a.plot(x,y,color=col,lw=2.5,label=label,ls=dash)
    a.set(xlim=(-.75,1.75),ylim=(0,.76),yticks=[0,.2,.4,.6],xticks=[0,.5,1],
          xticklabels=["35%","40%","45%"],xlabel="Position along the share axis",
          ylabel="Squared wave at depth ¼")
    a.legend(loc="upper center",frameon=False,ncol=2,fontsize=10)
    a.set_title("Same energy histogram, different timing",loc="left",color=ink,pad=11)
    rows=[r for r in read("sheettime-tails") if int(r["nodes"])==820]
    cuts=np.array([float(r["cut"]) for r in rows])
    for name,label,col in [("common","Best two-color score",orange),("flat","Flat",blue),("tent","Triangle",green)]:
        y=[float(r[name]) for r in rows]
        b.plot(cuts,y,color=col,marker="o",lw=2)
        b.text(cuts[0],y[0]+(-1.7 if name=="tent" else 1),label,color=col)
    b.set_xscale("log",base=2)
    b.set(ylim=(0,24),xlabel="Largest delay included  ×  total angular frequency",
          ylabel="Contribution to mean absolute scaled delay")
    b.set_xticks(cuts[::2],labels=[str(round(c)) for c in cuts[::2]])
    b.set_title("Long waits change the mean",loc="left",color=ink,pad=11)
    fig.savefig(ROOT/"sheettime.png",dpi=180)
    plt.close(fig)


if __name__=="__main__":
    draw()
