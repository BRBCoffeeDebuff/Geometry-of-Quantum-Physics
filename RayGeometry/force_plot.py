"""Departures from the sudden-switch curve and a control with a third level."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT, read, style, blue, green, gray, orange, ink
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.65))
fig.subplots_adjust(left=.078,right=.977,bottom=.17,top=.78,wspace=.29)
fig.text(.055,.92,"How much can a change in force move a state?",fontsize=17,weight="bold")
a.set_title("Reverse the force from +½ to −½",loc="left",fontsize=12,pad=14)
rows=read("force-time")
xs=[float(row["t"]) for row in rows]
ts=np.linspace(0,7,250)
a.plot(ts,np.exp(-np.sinc(ts/(2*np.pi))**2),color=blue,lw=2,label="Oscillator formula")
a.plot(xs,[float(r["oscillator"]) for r in rows],"o",ms=3.8,color=blue,label="18 levels")
a.plot(xs,[float(r["spin"]) for r in rows],".-",lw=1.7,color=orange,label="Two levels")
a.set(xlabel="Switch duration × angular frequency",ylabel="Chance of the new ground state",ylim=(.3,1.03),xlim=(-.1,7.1))
a.legend(frameon=False,loc="lower right",fontsize=10)
b.set_title("Make the third level easy to reach",loc="left",fontsize=12,pad=14)
rows=read("force-link")
xs=[float(r["r"]) for r in rows]
b.axhline(1,ls=":",lw=2,color=gray,label="Unit limit proposed at zero")
b.semilogy(xs,[float(r["upper"]) for r in rows],color=green,lw=2.6,label="Excess energy / gap")
b.semilogy(xs,[float(r["chord2"]) for r in rows],color=orange,ls="--",lw=1.9,label="Excitation probability")
b.set(xlabel="Starting force  (change = 0.001)",ylabel="Value divided by squared force change",xlim=(0,.28),ylim=(.08,1200))
b.legend(frameon=False,loc="lower left",fontsize=10)
for ax in (a,b):
    ax.grid(axis="y",alpha=.14)
fig.savefig(ROOT/"force.png",dpi=180)
