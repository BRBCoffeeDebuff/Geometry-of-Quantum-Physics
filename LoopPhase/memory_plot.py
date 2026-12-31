"""Plot exact flag and memory-return probabilities from the enumeration."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT, read, style, ink, blue, orange, green, gray

style(plt)
data = read("memory-data")
fig,(a,b) = plt.subplots(1,2,figsize=(10.7,4.35))
fig.subplots_adjust(left=.077,right=.967,bottom=.20,top=.735,wspace=.25)
fig.text(.03,.927,"A fresh blank can hide energy moving in either direction",fontsize=16,weight="bold")
fig.text(.03,.850,"Two devices at inverse temperatures 0.2 and 2.2. Every probability includes all launches.",color=gray)
x = np.arange(4)
for ax,title in zip((a,b),("Start both ways with a blank","Randomize the reverse bit")):
    ax.set_title(title,loc="left",fontsize=12,weight="bold",pad=9)
    ax.spines["left"].set_visible(False)
    ax.grid(axis="y",alpha=.18)
    ax.set_axisbelow(True)
    ax.set_xticks(x,["Off","¼","½","Full"])
    ax.set_xlabel("Fraction of the allowed transition",labelpad=8)
    ax.set_xlim(-.29,3.42)
    ax.tick_params(axis="both",length=0,pad=7)
for j,(label,col) in enumerate((("still",blue),("transfer",orange))):
    rows = [r for r in data if r["row"]=="right" and r["device"]==label]
    a.bar(x+(j-.5)*.25,[100*float(t["fresh1"]) for t in rows],width=.234,color=col)
    rates = [100*float(t["blank"]) for t in rows]
    b.plot(x,rates,marker="o",lw=2.4,color=col,ms=8-j*3)
    b.text(3.31,rates[-1]+.32,f"{rates[-1]:.2f}%",color=col,ha="right",weight="bold")
a.set_ylim(0,4)
a.set_ylabel("Reverse flag (%)")
a.text(.02,.90,"No transfer",transform=a.transAxes,weight="bold",color=blue)
a.text(.02,.77,"Opposite transfers",transform=a.transAxes,weight="bold",color=orange)
b.set_ylim(49.6,55.9)
b.set_ylabel("Return to blank (%)")
b.text(.03,.90,"Opposite transfers",transform=b.transAxes,weight="bold",color=orange)
b.text(1.08,50.37,"No transfer",weight="bold",color=blue)
fig.savefig(ROOT/"memory.png",dpi=180)
