"""40S. Two distinct readings on the leading tails from the simulation."""
from common import style,ROOT,read,green,blue,ink,gray,orange
import matplotlib.pyplot as plt


def draw():
    style(plt)
    fig,axes=plt.subplots(1,2,figsize=(12,4.7),layout="constrained")
    rows=[r for r in read("earlyshare-curve") if float(r["t"])<=-.27]
    t=[float(r["t"]) for r in rows]
    for ax,tag,title in zip(axes,["","_energy"],["First output arrival","Energy from both outputs"]):
        ax.axvline(-.5,color=gray,alpha=.5,lw=1)
        for key,label,color,dash in [("output","Pair",orange,"-"),("input","Input",blue,"-"),
                                     ("later","Pair delayed by 1",green,"--")]:
            y=[100*float(r[key+tag]) for r in rows]
            ax.plot(t,y,dash,color=color,label=label,lw=2.4)
            val=y[t.index(-.5)]
            ax.scatter(-.5,val,color=color,zorder=5,s=22)
            if key!="later":
                ax.annotate(f"{val:.2f}%",(-.5,val),xytext=(-8,4),textcoords="offset points",
                            ha="right",color=color)
        ax.set_title(title,loc="left",color=ink,pad=11)
        ax.set(xlabel="Cutoff relative to the pulse center",xlim=(-3.3,-.27),ylim=(0,29),
               xticks=[-3,-2.5,-2,-1.5,-1,-.5],ylabel="Fraction accumulated by the cutoff (%)")
        ax.legend(frameon=False,loc="upper left")
    fig.savefig(ROOT/"earlyshare.png",dpi=180)
    plt.close(fig)


if __name__=="__main__":
    draw()
