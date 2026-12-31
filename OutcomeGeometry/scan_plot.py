"""The shaded energy integral is a phase only for the specified source law."""
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np
from common import ROOT, read, style, gray, green, orange, blue

style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(10.7,4.4),layout="constrained")
curves = read("scan-power")
for name,col,lbl in (("clock_1",orange,"Wave I"),("clock_0",blue,"Wave II")):
    p = [r for r in curves if r["source"]==name]
    x = np.array([float(r["delay"]) for r in p])/(2*np.pi)
    y = [float(r["imbalance"]) for r in p]
    a.plot(x,y,color=col,lw=2.2,label=lbl)
    a.fill_between(x,0,y,color=col,alpha=.09)
a.axhline(0,color=gray,lw=.8)
a.set(xlim=(0,1/3),xlabel="Delay in periods",ylabel="Mean energy difference in clock units",
      xticks=[0,1/12,1/6,1/4,1/3],xticklabels=["0","1/12","1/6","1/4","1/3"])
a.set_title("The signed areas give the phases",loc="left",weight="bold",pad=12)
a.legend(loc="lower left",frameon=False,ncol=2,fontsize=10)
a.set_ylim(-1.1,.88)
a.text(.115,.69,"Wave I    0.217 radians",color=orange)
a.text(.115,.54,"Wave II   0 radians",color=blue)
q = read("scan-curve")
for name,col,lbl in (("one",blue,"One quantum"),("coherent",orange,"Coherent"),("zero_or_two",green,"Zero or two")):
    rows = [r for r in q if r["source"]==name]
    x = np.array([float(r["t"]) for r in rows])/(2*np.pi)
    y = [float(r["direct_plus"]) for r in rows]
    b.plot(x,y,color=col,lw=2.2,label=lbl)
    b.scatter(.25,y[60],color=col,s=40,zorder=4)
b.axvline(.25,color=gray,ls=":",lw=1)
b.set(xlim=(0,1),ylim=(-.035,1.04),xlabel="Controlled delay in periods",ylabel="Plus probability",
      xticks=[0,.25,.5,.75,1],xticklabels=["0","1/4","1/2","3/4","1"])
b.legend(loc="upper right",frameon=False,fontsize=9)
b.set_title("Same mean scan, three outcomes",loc="left",weight="bold",pad=12)
b.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
for ax in (a,b):
    ax.grid(axis="y",alpha=.1)
fig.savefig(ROOT/"scan.png",dpi=180)
