"""Distinguish three kinds of records and two correlated erasures."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,ROOT,style,green,blue,orange,gray
from marks import frontier


def main():
    style(plt)
    fig,(a,b)=plt.subplots(1,2,figsize=(11.8,4.55),layout="constrained")
    rows={r["kind"]:float(r["direct"])*100 for r in read("marks-data") if r["M"]=="8"}
    tags=["energy","shared_erasure","independent_erasure","sites","ordered"]
    vals=[rows[k] for k in tags]
    a.barh(range(len(vals)),vals,color=[green,blue,blue,orange,orange],height=.62)
    a.set_yticks(range(len(vals)),labels=["Total energy","Two copies, shared gaps",
                  "Two independent reports","Occupied sites","Sites and colors"])
    a.set(xlim=(0,125),xlabel="Exact pair recovered (% of all trials)")
    a.set_xticks([0,25,50,75,100])
    a.invert_yaxis()
    for j,x in enumerate(vals):
        a.text(x+2,j,f"{x:.2f}%",va="center")
    a.set_title("What the record preserves",loc="left",weight="bold")
    x=np.linspace(0,1,501)
    for p,c in ((0.,gray),(.5,green),(.8,blue),(1.,orange)):
        z=[rows["energy"]*frontier(28,p,u)[0] for u in x]
        b.plot(100*x,z,color=c,lw=2,label="No site requirement" if not p else f"Sites ≥ {p:.0%}")
    b.set(xlim=(0,100),ylim=(0,104),xlabel="Required exact assignment accuracy (%)",
          ylabel="Maximum pair recovery (%)")
    b.set_title("How much can a reader learn?",loc="left",weight="bold")
    b.legend(frameon=False,fontsize=9,loc="upper right")
    b.grid(axis="y",alpha=.14)
    fig.savefig(ROOT/"marks.png",dpi=180)
    plt.close(fig)


if __name__=="__main__":
    main()
