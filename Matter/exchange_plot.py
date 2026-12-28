"""Plot the two-mode proof and the price of a small number of settings."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

root=Path(__file__).resolve().parent


def table(name):
    return np.genfromtxt(root/("exchange-"+name+".csv"),delimiter=",",names=True,dtype=None,encoding="utf8")


def plot():
    designs=table("designs")
    test=table("outputs")
    ink,blue,rust="#183747","#116780","#B74829"
    plt.rcParams.update({"font.size":10,"axes.spines.top":False,"axes.spines.right":False,
                         "axes.edgecolor":"#B7C7CF","text.color":ink,"xtick.color":ink,
                         "ytick.color":ink,"axes.labelcolor":ink})
    fig,axs=plt.subplots(1,3,figsize=(13.3,4.7),gridspec_kw={"width_ratios":[1.18,1,1.14]})
    fig.subplots_adjust(left=.06,right=.972,bottom=.24,top=.71,wspace=.41)
    fig.text(.052,.895,"Can we tell which exchange rule is at work?",size=17,weight="bold")
    for ax,title in zip(axs,["Two controlled modes","Same input, opposite rules","The cost of fewer settings"]):
        ax.set_title(title,fontsize=11.6,loc="left",pad=14,weight="bold",color=ink)
        ax.set_axisbelow(True)
        ax.grid(axis="y",color="#E1E9EE",lw=.7)
    ax=axs[0]
    for i,(label,lo,hi) in enumerate([("One setting",1,0),("Three",2/3,1/3),("Four",.75,.25)]):
        for y,x1,x2,c in [(2-i+.13,0,hi if i else 1,blue),(2-i-.13,lo if i else 0,1,rust)]:
            if i==2:
                xx=x2 if c==blue else x1
                ax.scatter(xx,y,c=c,s=55)
            else:
                ax.plot([x1,x2],[y,y],color=c,lw=7,solid_capstyle="round")
    ax.set_ylim(-.38,2.43)
    ax.set_yticks([0,1,2],["Four","Three","One"])
    ax.set_xticks([0,1/3,2/3,1],["0","1/3","2/3","1"])
    ax.set_xlabel("Possible mean split probability")
    ax.axvline(.5,color=ink,lw=.8,ls=":")
    ax=axs[1]
    for sign,col in [(1,blue),(-1,rust)]:
        rows=test[(test["modes"]==2)&(test["T"]==.5)&(test["sign"]==sign)]
        ax.scatter(np.arange(len(rows)),rows["split"],color=col,s=17)
    ax.set_ylim(0,1)
    ax.set_yticks([0,1/3,.5,2/3,1],["0","1/3","1/2","2/3","1"])
    ax.axhspan(1/3,2/3,facecolor="#F0F3F5",zorder=0)
    ax.text(17,.5,"Separated by three settings",fontsize=9,ha="center",va="center")
    ax.set_xlabel("Simulated input index")
    ax.set_ylabel("Mean split probability")
    ax=axs[2]
    for name,c,label in [("complete",ink,"Full set"),("minimal","#7D5293","Minimal examples")]:
        s=designs[designs["name"]==name]
        ax.semilogy(s["modes"],s["margin"],marker="o",label=label,color=c)
    ax.set_xticks(np.arange(2,9))
    ax.set_ylim(1e-13,2)
    ax.set_xlabel("Number of internal modes")
    ax.set_ylabel("Guaranteed gap  (log scale)")
    ax.legend(loc="lower left",fontsize=9,frameon=False)
    fig.text(.053,.798,"Bosons",color=blue,weight="bold")
    fig.text(.13,.798,"Fermions",color=rust,weight="bold")
    fig.text(.053,.05,"These examples assume access to every internal mode. A hidden antisymmetric pair can reverse all visible signs.",fontsize=9.5)
    fig.savefig(root/"exchange.png",dpi=175)
    plt.close(fig)


if __name__=="__main__":
    plot()
