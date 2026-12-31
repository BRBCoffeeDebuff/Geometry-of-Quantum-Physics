"""Matched clock distances in a complete interval, with an internal phase difference."""
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,orange,green,gray

style(plt)
fig,(a,b,c) = plt.subplots(1,3,figsize=(13.4,4.25),layout="constrained",width_ratios=(1,1.2,1))
data = read("span-curve")
q = read("span-spectrum")
def values(rows,k):
    return [float(r[k]) for r in rows]

for name,color,ls in (("first",blue,"-"),("second",orange,"--")):
    a.plot(values(q,"omega"),values(q,name),c=color,ls=ls,lw=2.2,label=name.capitalize()+" wave")
    b.plot(values(data,"t"),values(data,name+"_sq"),c=color,ls=ls,lw=2.2)
a.set(xlabel="Angular frequency in window units",ylabel="Action per frequency unit",xlim=(0,12),ylim=(0,.36))
a.set_title("Two positive spectra",weight="bold",loc="left",pad=12)
a.legend(frameon=False,fontsize=10)
b.axvspan(0,1,color=green,alpha=.1)
b.axvline(1,ls=":",color=green)
b.set(xlim=(0,4.2),xlabel="Delay in window lengths",ylabel="Squared distance",ylim=(-.05,2.96))
b.text(.73,.68,"Exact match",rotation=90,ha="center",color=green)
b.set_title("No difference up to one",weight="bold",loc="left",pad=12)
q = data[:101]
c.plot(values(q,"t"),[1000*t for t in values(q,"phase_gap")],lw=2.3,color=green)
g = 1000*float(q[85]["phase_gap"])
c.scatter(.85,g,s=42,color=green)
c.annotate("4.28 mrad",(.85,g),(.21,6.1),arrowprops=dict(arrowstyle="-",color=gray))
c.set(xlim=(0,1),xlabel="Delay in window lengths",ylabel="Phase difference in milliradians")
c.set_title("A phase difference inside",weight="bold",loc="left",pad=12)
for ax in (a,b,c):
    ax.grid(axis="y",alpha=.14)
fig.savefig(ROOT/"span.png",dpi=180)
