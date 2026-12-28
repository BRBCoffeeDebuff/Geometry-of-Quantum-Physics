"""Matched controls and timing contrast from the translated waveforms."""
from join import ROOT
import numpy as np
from matplotlib import pyplot as plt
from matplotlib.ticker import PercentFormatter

ink,green,blue,orange,gray="#18374c","#007464","#385b95","#ba4b21","#536a7b"
plt.rcParams.update({"font.size":10.8,"axes.spines.top":False,"axes.spines.right":False,
    "text.color":ink,"xtick.color":ink,"ytick.color":ink,"axes.labelcolor":ink,"axes.edgecolor":ink})
def read(name):
    return np.genfromtxt(ROOT/("arrival-"+name+".csv"),names=True,delimiter=",",encoding="utf8",dtype=None)
p=read("profiles")
summary=read("cases")
summary=summary[summary["case"]=="base"]
fig=plt.figure(figsize=(14.8,6.7))
fig.text(.04,.912,"The same input clock can hide two different arrivals",fontsize=21,weight="bold")
fig.text(.04,.837,"Reverse a phase sweep shared by both polarizations. Two delays turn that hidden change into a measurable shift in time.",fontsize=12.3,color=gray)
gs=fig.add_gridspec(1,3,left=.063,right=.975,wspace=.358,width_ratios=[1.,.82,1.21],top=.69,bottom=.236)
a,b,c=[fig.add_subplot(gs[i]) for i in range(3)]
a.set_title("1    Before the delays",loc="left",weight="bold",pad=15)
b.set_title("2    Fraction delayed again",loc="left",weight="bold",pad=15)
c.set_title("3    Both outputs together",loc="left",weight="bold",pad=15)
for j,(color,label) in enumerate(((green,"Sweep A"),(orange,"Sweep B"))):
    data=p[p["h"]==1-2*j]
    a.plot(data["x"],data["input_total"],color=color,lw=3 if not j else 2,
           linestyle="-" if not j else (0,(2,3)))
    q=summary[j]["positive"]
    b.bar(j,q,width=.6,color=color)
    b.text(j,q+.022,f"{q:.1%}",weight="bold",ha="center",color=color)
    c.plot(data["x"],data["total"],color=color,lw=2.6,label=label)
    center=summary[j]["analytic"]
    c.axvline(center,color=color,ls="--",lw=1.3)
    c.text(center+(.1 if not j else -.1),.424,f"{center:.3f}",ha="left" if not j else "right",color=color,weight="bold")
a.text(.5,.9,"Same arrival profile",ha="center",color=ink,transform=a.transAxes)
a.set(xlabel="Input time  (pulse widths)",ylabel="Normalized power density",xlim=(-4,4),ylim=(0,.51))
b.set(xticks=[0,1],xticklabels=["Sweep A","Sweep B"],ylim=(0,1.078),xlim=(-.67,1.67))
b.yaxis.set_major_formatter(PercentFormatter(1,0))
c.set(xlabel="Output time  (pulse widths)",xlim=(-4.6,5.6),ylim=(0,.48),ylabel="Normalized power density")
c.legend(loc="upper left",frameon=False,fontsize=9.5)
for ax in (a,b,c):
    ax.grid(axis="y",color="#d4e0e6",lw=.8)
    ax.set_axisbelow(True)
fig.text(.04,.092,"Dashed vertical lines mark predicted means. With a 10 ps input width, they are 7.63 ps apart. Times use a common calibrated reference.",size=11.1)
fig.text(.04,.041,"These are ideal optical calculations. The first delay compares light from different moments. The second gives more travel time to the sum of the two waves.",size=10.5,color=gray)
fig.savefig(ROOT/"arrival.png",dpi=170,facecolor="white")
