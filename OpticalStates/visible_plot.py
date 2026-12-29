"""40V. Display inclusive spectral energy and event bounds separately."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,ROOT,orange,green,blue,ink,gray


def draw():
    style(plt)
    fig,(a,b)=plt.subplots(1,2,figsize=(12,4.8),layout="constrained")
    data=read("visible-spectrum")
    def col(rows,k):
        return np.array([float(r[k]) for r in rows])
    for lo,c,label in [(True,blue,"Reference"),(False,orange,"Half an octave higher")]:
        group=[r for r in data if (float(r['E'])<1.1)==lo]
        a.plot(col(group,"z"),col(group,"energy"),color=c,label=label,lw=1.9)
    a.axvspan(0,.02,color=gray,alpha=.22)
    a.set(xlabel="Outgoing frequency / incident frequency",
          ylabel="Fraction of energy per unit frequency ratio",xlim=(0,1),ylim=(0,3.6))
    a.legend(loc="upper right",frameon=False)
    a.set_title("Where the converted energy goes",loc="left",color=ink,pad=10)
    data=[r for r in read("visible-curve") if r["E"]=="1"]
    t=100*col(data,"cut")
    b.plot(t,100*col(data,"estimate"),"--",lw=2,color=orange,label="Estimate at band center")
    b.plot(t,100*col(data,"worst"),lw=2.6,color=green,label="Proved minimum across band")
    b.scatter([2.002],[66.7778],color=green,zorder=4)
    b.text(3.5,67,"66.77%",color=green)
    b.axvline(2.002,color=gray,alpha=.45,lw=1,zorder=1)
    b.set(xlabel="Lowest visible frequency  (% of total)",
          ylabel="Lower bound on two or more visible quanta (%)",ylim=(-3,100),xlim=(0,22))
    b.legend(loc="upper right",frameon=False,fontsize=10)
    b.set_title("How many launches must give a pair?",loc="left",color=ink,pad=10)
    fig.savefig(ROOT/"visible.png",dpi=180)
    plt.close(fig)


if __name__=="__main__":
    draw()
