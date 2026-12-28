"""Render Note 25A from the two simulated image tables."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path

root = Path(__file__).resolve().parent
def read(name):
    return np.genfromtxt(root/(name+".csv"), delimiter=",", names=True, dtype=None, encoding="utf8")


def draw():
    c = "#1B344A"
    a = ["#156387","#BC4B2E","#06775C"]
    plt.rcParams.update({"font.family":"DejaVu Sans","font.size":10,
                         "axes.spines.top":False,"axes.spines.right":False,
                         "axes.edgecolor":"#BECBD3","text.color":c,
                         "xtick.color":c,"ytick.color":c,"axes.labelcolor":c})
    raw, focus = read("profiles"),read("focused-images")
    fig, axs = plt.subplots(1,3,figsize=(12.8,4.6))
    fig.subplots_adjust(left=.068,right=.975,bottom=.19,top=.72,wspace=.34)
    fig.text(.06,.915,"How a wave can hide a different energy law",weight="bold",size=17)
    for ax,head in zip(axs,["Same width, different shapes","Cancel the expected spreading","What the camera can miss"]):
        ax.set_title(head,loc="left",size=11.5,weight="bold",color=c,pad=12)
        ax.grid(axis="y",color="#DFE7EC",lw=.7)
        ax.set_axisbelow(True)
        ax.set_xlabel("Position  x")
    axes = axs[2]
    axes.axvspan(0,2,color="#E5EDF2",alpha=.9,lw=0)
    for j,(law,label) in enumerate(zip(["ordinary","single","convex"],
                                       ["Ordinary kinetic law","One harmonic","Convex alternative"])):
        f=raw[(raw["law"]==law) & (raw["beta"]==(3 if j==2 else 1))]
        g=focus[focus["law"]==law]
        style=dict(color=a[j],lw=2,ls=["-","--",(0,(2,1.5))][j],label=label)
        axs[0].plot(f["x"],f["base"],**style)
        axs[1].plot(g["x"],g["density"],**style)
        if j!=1:
            axes.semilogy(g["x"],np.maximum(g["density"],1e-15),**style)
    for ax in axs[:2]:
        ax.set_xlim(-4,4)
        ax.set_ylim(bottom=0)
        ax.set_ylabel("Probability density")
    axes.set_xlim(0,8)
    axes.set_ylim(1e-8,2)
    axes.set_ylabel("Density on a logarithmic scale")
    axes.text(1,1.7e-6,"In frame",ha="center",size=9)
    axes.annotate("Weak outer peaks",xy=(6,3.3e-5),xytext=(3.05,.01),
                  arrowprops=dict(arrowstyle="->",color=c),fontsize=9)
    fig.legend(*axs[0].get_legend_handles_labels(),loc="upper left",bbox_to_anchor=(.053,.89),
               ncol=3,frameon=False)
    fig.text(.063,.032,"Each curve starts with the same momentum distribution. The right panel enlarges the faint wings of two refocused waves.",size=9)
    fig.savefig(root/"free.png",dpi=175)
    plt.close(fig)


if __name__ == "__main__":
    draw()
