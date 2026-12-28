"""The passive constraint and what a finite device can deliver."""
from common import ROOT, read, style, gray, green, blue, orange
import numpy as np
import matplotlib.pyplot as plt

style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(11.85,5.9))
fig.subplots_adjust(left=.085,right=.964,top=.72,bottom=.23,wspace=.285)
fig.text(.04,.92,"How soon can a passive device release a flash?",weight="bold",size=16)
fig.text(.04,.84,"Two equal flashes transmit 80% together, or 20% when the second is reversed. These readings constrain a single flash.",color=gray)
row = read("pairs-data")[3]
t = np.linspace(-1,1,1201)
d = np.cos(np.pi*t)
a.plot(t,100*.32/(1+.6**2-1.2*d),color=orange,lw=2.3,ls="--",label="Unrestricted prediction")
a.plot(t,100/np.maximum(1,float(row["a"])-float(row["b"])*d),color=green,lw=2.5,label="Passive limit")
a.axhspan(100,213,alpha=.065,color=orange)
a.text(-.93,115,"Requires gain",color=orange,size=10)
a.set(xlim=(-1,1),ylim=(0,213),xticks=[-1,-.5,0,.5,1],xlabel="Frequency offset (half cycles per slot)",ylabel="Transmitted power (%)")
a.set_title("Where the ordinary optimum fails",weight="bold",loc="left",pad=13,size=12)
a.legend(loc="upper left",fontsize=9.4,frameon=True,framealpha=1,edgecolor="none")
rows = [r for r in read("pairs-filters") if int(r["feasible"])]
y = [100*float(r["first"]) for r in rows]
x = np.arange(len(y))
b.plot(x,y,color=blue,lw=2,marker="o")
b.axhline(100*float(row["sharp"]),color=green,lw=2,ls="--")
b.text(-.14,23.14,"22.99% upper limit",color=green,size=10)
for u,v in zip(x,y):
    b.text(u,v-.25,f"{v:.2f}%",size=9.7,ha="center")
b.set(xlim=(-.4,3.4),ylim=(20.5,23.45),xticks=x,xticklabels=[r["order"] for r in rows],
      xlabel="Filter order (largest tap delay in slots)",ylabel="First-slot share of one flash (%)")
b.set_title("Approaching the limit with finite devices",weight="bold",loc="left",pad=13,size=12)
for ax in (a,b):
    ax.set_axisbelow(True)
    ax.grid(axis="y",alpha=.18)
fig.text(.04,.077,"Every blue point obeys both pair readings and sends 50% of the single flash through in total. All remaining power enters a second port.",size=9.85,color=gray)
fig.text(.04,.034,"The limiting curve touches 100% on a whole interval. Finite passive devices can approach that curve arbitrarily closely.",size=9.85,color=gray)
fig.savefig(ROOT/"pairs.png",dpi=180)
