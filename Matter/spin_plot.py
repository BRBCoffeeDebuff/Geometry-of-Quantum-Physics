"""Draw the measured sign and the calibrated range from spin.py tables."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path
root=Path(__file__).resolve().parent


def data(name):
    return np.genfromtxt(root/("spin-"+name+".csv"),delimiter=",",names=True,dtype=None,encoding="utf8")


def plot():
    turns=data("turns")
    turns=turns[(turns["extra_phase"]==0)&(turns["visibility"]==1)]
    tests=data("floor")
    tests=tests[tests["x"]==tests["z"]]
    controls=data("ambiguous")
    ink,blue,rust,green="#20374B","#126081","#BA4928","#027659"
    plt.rcParams.update({"font.size":10,"axes.spines.top":False,"axes.spines.right":False,
                         "axes.edgecolor":"#BCC9D1","text.color":ink,"xtick.color":ink,
                         "ytick.color":ink,"axes.labelcolor":ink})
    fig,axs=plt.subplots(1,3,figsize=(13,4.55),gridspec_kw={"width_ratios":[1,1.13,1.16]})
    fig.subplots_adjust(left=.065,right=.98,bottom=.22,top=.735,wspace=.28)
    fig.text(.057,.89,"Two half turns in opposite orders",size=18,weight="bold")
    for ax,title in zip(axs,["Ideal perpendicular turns","How well must we set the axes?","Same six readings, different results"]):
        ax.set_title(title,fontsize=11,loc="left",pad=14,weight="bold",color=ink)
        ax.set_ylim(-5,110)
        ax.set_yticks([0,25,50,75,100])
        ax.set_axisbelow(True)
        ax.grid(axis="y",color="#E1E8EB")
    ax=axs[0]
    ticks=np.arange(6)
    vals=100*turns["order_minus"]
    ax.vlines(ticks,0,vals,color=blue,lw=2.5)
    ax.scatter(ticks,vals,s=72,color=[rust,blue]*3,zorder=3)
    ax.set_xticks(ticks,["0","½","1","3/2","2","5/2"])
    ax.set_xlim(-.45,5.45)
    ax.set_xlabel("Spin")
    ax.set_ylabel("Difference port  (%)")
    ax=axs[1]
    x=100*tests["x"]
    y=100*tests["observed"]
    ax.fill_between(x,y,100,color="#DDF0E9")
    ax.plot(x,y,color=green,lw=2.4)
    ax.scatter([99],[96.04],color=green)
    ax.text(56,76,"Allowed range",color=green)
    ax.annotate("At least 96.04%",xy=(99,96.04),xytext=(81,28),fontsize=9,
                arrowprops=dict(arrowstyle="->",color=ink,connectionstyle="arc3,rad=.25"))
    ax.set_xlim(48,102)
    ax.set_xlabel("Equal target scores  (%)")
    ax=axs[2]
    heights=100*controls["minus"]
    ax.bar(range(4),heights,color=[rust,blue,blue,blue],width=.62)
    for i,y in enumerate(heights):
        ax.text(i,y+2.2,f"{y:.1f}".rstrip("0").rstrip(".")+"%",ha="center",fontsize=9)
    ax.set_xticks(range(4),["Same\naxis","One sign\nchanged","Random\nPauli","Two axes\nin a plane"],fontsize=9)
    fig.text(.055,.043,"Each path uses both devices once. The last panel keeps every individual axis score fixed while changing the second device.",fontsize=9.5)
    fig.savefig(root/"spin.png",dpi=175)
    plt.close(fig)


if __name__=="__main__":
    plot()
