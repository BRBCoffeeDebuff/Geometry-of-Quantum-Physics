"""Render the regular sampling counterexample and the conditional mode limits."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path
root = Path(__file__).resolve().parent


def read(name):
    return np.genfromtxt(root/(name+".csv"), delimiter=",", names=True, dtype=None, encoding="utf8")


def plot():
    data, bands = read("orbit-path"), read("orbit-bands")
    hit = data[data["variant"]=="alias"]
    regular = hit[hit["regular"]==1]
    color = "#203849"
    blue = "#09687F"
    rust = "#C25632"
    plt.rcParams.update({"font.size":10,"axes.spines.top":False,"axes.spines.right":False,
                         "axes.edgecolor":"#BCC7CC","text.color":color,
                         "xtick.color":color,"ytick.color":color,"axes.labelcolor":color})
    fig,axes = plt.subplots(1,3,figsize=(13,4.8),gridspec_kw={"width_ratios":[1,1.25,1.2]})
    fig.subplots_adjust(left=.055,right=.982,bottom=.20,top=.745,wspace=.36)
    fig.text(.05,.89,"What can one orbit tell us about an energy ladder?",weight="bold",size=17)
    ax = axes[0]
    ax.set_aspect("equal")
    theta = hit["t"]
    ax.plot(hit["real"],hit["imag"],color=rust,lw=1.4)
    ax.plot(np.sqrt(2)*np.cos(theta),-np.sqrt(2)*np.sin(theta),color=blue,lw=1.3)
    ax.scatter(regular["real"],regular["imag"],s=22,c=blue)
    ax.set_xlabel("Position  /  √2")
    ax.set_ylabel("Momentum  /  √2")
    ax.set_title("The 16 checks agree",loc="left",color=color,weight="bold",pad=13,fontsize=12)
    ax.set_xticks([-1,0,1])
    ax.set_yticks([-1,0,1])
    ax=axes[1]
    ax.set_title("Between the checks",loc="left",color=color,weight="bold",pad=13,fontsize=12)
    ax.plot(theta/(2*np.pi),100*hit["miss"],color=rust,lw=1.9)
    ax.scatter(regular["t"]/(2*np.pi),100*regular["miss"],s=30,c=blue,zorder=3)
    ax.axhline(39.4816,color=color,lw=1,ls="--")
    ax.text(.5,44,"39.5% mean failure",ha="center",bbox=dict(fc="white",ec="none",pad=2))
    ax.set_xticks([0,.0625,.125,.1875,.25],["0","1/16","1/8","3/16","1/4"])
    ax.set_xlim(-.012,.262)
    ax.set_ylim(-5,90)
    ax.set_ylabel("Failure to refocus  (%)")
    ax.set_xlabel("Fraction of a turn")
    ax = axes[2]
    ax.set_title("If all random checks pass",loc="left",color=color,weight="bold",pad=13,fontsize=12)
    x=bands["mode"][:10]
    y=bands["guaranteed"][:10]*100
    ax.bar(x,y,color=[blue if v>=95 else "#9CB7C0" for v in y],width=.72)
    ax.axhline(95,color=rust,ls="--",lw=1.3)
    ax.set_xticks(x)
    ax.set_ylim(0,108)
    ax.set_xlabel("Prepared Hermite mode")
    ax.set_ylabel("Minimum in its energy band  (%)")
    for ax in axes:
        ax.set_axisbelow(True)
        ax.grid(axis="y",color="#E7EBED",lw=.65)
    fig.text(.05,.045,"Left and center show a simulated fault. Right shows a separate, hypothetical limit from 100,000 randomized trials with no failures.",size=10)
    fig.savefig(root/"orbit.png",dpi=175)
    plt.close(fig)


if __name__=="__main__":
    plot()
