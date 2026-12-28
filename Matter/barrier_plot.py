"""Show the fixed-length slab test and two independent readings of a phase slope."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

root=Path(__file__).resolve().parent


def draw():
    curve=np.genfromtxt(root/"resonance.csv",delimiter=",",names=True,dtype=None,encoding="utf8")
    curve=curve[curve["profile"]=="flat"]
    data=np.genfromtxt(root/"phase-delay.csv",delimiter=",",names=True,dtype=None,encoding="utf8")
    rows=data[(data["profile"]=="flat") & (data["step"]==3e-6)]
    blue="#165F7A"
    rust="#BD4F2E"
    dark="#193446"
    grid="#DCE7EB"
    plt.rcParams.update({"font.size":10,"axes.spines.top":False,"axes.spines.right":False,
                         "axes.edgecolor":"#BBCDD4","text.color":dark,"xtick.color":dark,
                         "ytick.color":dark,"axes.labelcolor":dark})
    fig,axs=plt.subplots(1,3,figsize=(13.2,4.55),gridspec_kw={"width_ratios":[1.13,1.35,.92]})
    fig.subplots_adjust(left=.04,right=.975,bottom=.20,top=.72,wspace=.39)
    fig.text(.04,.89,"The same amount of barrier can block the wave or let it all through",size=16,weight="bold")
    for ax,heading in zip(axs,["Move just one slab","What gets through?","Same phase, different slopes"]):
        ax.set_title(heading,fontsize=11.6,loc="left",pad=15,color=dark,weight="bold")
    ax=axs[0]
    ax.axis("off")
    for i,(name,gap) in enumerate([("Touching",0),("Short gap",np.pi/2),("Long gap",3*np.pi/2)]):
        base=2-i
        ax.plot([0,2+2*np.pi],[base]*2,color="#A4BCC7")
        for a in (0,1+gap):
            ax.add_patch(plt.Rectangle((a,base),1,.39,facecolor=blue if a==0 else rust,zorder=3))
        ax.text(0,base+.52,name,fontsize=10.6)
    ax.set_xlim(-.1,8.4)
    ax.set_ylim(-.08,2.82)
    ax.text(0,-.4,"Fixed source and detector positions",fontsize=9.4)
    ax=axs[1]
    ax.plot(curve["d"]/np.pi,100*curve["T"],lw=2.3,color=blue)
    ax.scatter([0,.5,1.5],[100*curve["T"][0],100,100],color=rust,zorder=4,s=42)
    ax.set_xticks([0,.5,1,1.5,2],["0","π/2","π","3π/2","2π"])
    ax.set_xlabel("Free gap at unit wave number")
    ax.set_ylabel("Transmission  (%)")
    ax.set_xlim(-.04,2.04)
    ax.set_ylim(0,108)
    ax.text(.02,22,"7.07%",color=rust,fontsize=10)
    ax.text(1,95,"100%",ha="center",color=rust,fontsize=10)
    ax.set_axisbelow(True)
    ax.grid(axis="y",color=grid)
    ax=axs[2]
    values=rows["phase_slope"]
    ax.bar([0,1],values,color=[blue,rust],width=.54)
    for i,v in enumerate(values):
        ax.text(i,v+.8,f"{v:.2f}",ha="center",weight="bold")
    ax.set_xticks([0,1],["Short gap","Long gap"])
    ax.set_ylabel("Phase slope in time units")
    ax.set_ylim(0,31)
    ax.set_xlim(-.55,1.55)
    ax.set_axisbelow(True)
    ax.grid(axis="y",color=grid)
    fig.text(.04,.038,"Calculated for two identical lossless slabs. The short and long gaps agree at the central frequency. Nearby frequencies distinguish them.",fontsize=9.5)
    fig.savefig(root/"barrier.png",dpi=175)
    plt.close(fig)


if __name__=="__main__":
    draw()
