"""43V. Boundary relaxation for three initial responses and a control."""
import matplotlib.pyplot as plt
from common import read,style,ink,blue,orange,gray,green,ROOT
style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(10.2,4))
rows = read("ballflow-data")
for p,c,name in [(1,orange,"Pure cubic"),(.9,gray,"90% cubic"),(.5,blue,"Equal mix"),(.1,green,"10% cubic")]:
    d = [x for x in rows if float(x["p"])==p]
    a.plot([float(x["t"]) for x in d],[float(x["cost"]) for x in d],lw=2.4,c=c,label=name)
a.set_title("A higher cost can persist",color=ink,weight="bold",loc="left",pad=10)
a.set_ylabel("Mean harmonic cost")
a.set_ylim(.98,2.06)
a.legend(frameon=False,fontsize=9,loc="center right")
d = [x for x in rows if float(x["p"])==.5]
t = [float(x["t"]) for x in d]
b.plot(t,[float(x["exterior"]) for x in d],c=blue,lw=2.6,label="Relaxation")
b.plot(t,[float(x["reverse"]) for x in d],c=orange,lw=2.3,label="Reversed sign")
b.axhline(.25,ls="--",c=gray,label="Unchanged")
b.axvline(2,c=gray,ls=":")
b.set_title("The meter sees the change",color=ink,weight="bold",loc="left",pad=10)
b.set_ylabel("Probability outside single shifts")
b.legend(frameon=False,fontsize=9,loc="center right",bbox_to_anchor=(1,.7))
for ax in (a,b):
    ax.set_xlabel("Calibrated relaxation time")
    ax.grid(axis="y",alpha=.15)
    ax.set_xlim(0,3)
fig.tight_layout(w_pad=2.7)
fig.savefig(ROOT/"ballflow.png",dpi=180)
