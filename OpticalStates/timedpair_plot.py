"""40W. Draw the window guarantee and the cost of the pulse edge."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,ROOT,orange,green,blue,ink,gray


def draw():
    style(plt)
    fig,(a,b)=plt.subplots(1,2,figsize=(12,4.7),layout="constrained")
    r=read("timedpair-curve")
    def col(rows,k):
        return np.array([float(v[k]) for v in rows])
    x=col(r,"half")/1000
    a.plot(x,100*col(r,"floor"),lw=2.5,color=green,label="Finite gate")
    a.plot(x,100*col(r,"infinite"),lw=1.8,ls="--",color=gray,label="Full collection")
    a.scatter(200,17.4562,color=green,zorder=3)
    a.annotate("17.45% minimum",(200,17.4562),xytext=(223,13.2),
               arrowprops=dict(arrowstyle="-",color=green),color=green)
    a.set(xlabel="Gate half-width  (thousands of time units)",ylabel="Coincidence floor (%)",
          xlim=(0,500),ylim=(0,20))
    a.legend(frameon=False,loc="lower right")
    a.set_title("Time allowed for the pair",loc="left",color=ink,pad=10)
    data=read("timedpair-controls")
    for name,label,c in [("sine","Tapered edges",blue),("square","Sharp edges",orange)]:
        part=[r for r in data if r["shape"]==name and r["delay"]=="0"]
        u=col(part,"half")/1000
        b.loglog(u,col(part,"missed"),marker="o",color=c,label=label,lw=2.4)
    b.set(xlabel="Gate half-width  (thousands of time units)",ylabel="Missed probability",
           ylim=(1.e-11,.2))
    b.set_xticks(u,labels=[str(int(k)) for k in u])
    b.set_title("One transmitted pulse as a control",loc="left",color=ink,pad=10)
    b.legend(frameon=False,loc="lower left",fontsize=10)
    fig.savefig(ROOT/"timedpair.png",dpi=180)
    plt.close(fig)


if __name__=="__main__":
    draw()
