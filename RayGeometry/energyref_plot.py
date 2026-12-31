"""A finite band of reference energy and the singular-clock obstruction."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,blue,green,gray,orange,ink
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,4.85))
fig.subplots_adjust(left=.08,right=.976,top=.78,bottom=.18,wspace=.32)
fig.text(.044,.92,"A dense set of lines can still miss the vacuum coherence",fontsize=16,weight="bold")
a.set_title("Match the mean energy of the clocks",loc="left",fontsize=12,pad=14)
rows=[r for r in read("energyref-data") if r["t"]=="1" and r["step"]=="0.015625"]
x=[float(r["mean"]) for r in rows]
for name,k,lab,c in [("comb","singular_floor","Discrete levels",orange),
                     ("continuous","ideal","Continuous band",green)]:
    a.semilogx(x,[float(r[name]) for r in rows],"o-",lw=2,ms=5,color=c,label=lab,base=2)
    a.axhline(float(rows[0][k]),color=c,ls="--",alpha=.8)
a.text(1.04,.603,"Discrete floor",color=orange,fontsize=10)
a.text(1.04,.367,"Ideal match",color=green,fontsize=10)
a.set(xlabel="Mean reference energy",ylabel="Acceptance of shifted pulse",ylim=(.31,.94),xticks=x,xticklabels=["1","4","16","64"])
a.legend(loc="upper right",frameon=False,fontsize=10)
b.set_title("How a numerical grid can hide the limit",loc="left",fontsize=12,pad=14)
rows=[r for r in read("energyref-bin") if r["spacing"]=="0.0625"]
x=[int(r["bins"]) for r in rows]
b.axhline(float(rows[0]["exact"]),color=orange,lw=2,label="Exact energy conservation")
b.semilogx(x,[float(r["grouped"]) for r in rows],"o-",color=blue,label="Mixing inside each bin",base=2,lw=2)
b.set(xlabel="Bins per line spacing",ylim=(.35,.69),ylabel="Acceptance of shifted pulse",xticks=x,xticklabels=x)
b.legend(loc="upper left",frameon=False,fontsize=10)
b.text(3.2,.379,"Mean energy = 16",color=gray,fontsize=10)
for ax in (a,b): ax.grid(axis="y",alpha=.13)
fig.savefig(ROOT/"energyref.png",dpi=180)
