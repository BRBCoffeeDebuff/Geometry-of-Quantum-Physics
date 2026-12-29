"""42B. Timing nodes and the detector gap as the timing range increases."""
import numpy as np
import matplotlib.pyplot as plt
from common import style,read,ink,orange,green,blue,ROOT
style(plt)
fig,(ax,ay)=plt.subplots(1,2,figsize=(12,4.8))
fig.subplots_adjust(left=.085,right=.97,bottom=.18,top=.76,wspace=.31)
fig.text(.03,.91,"Moving the measurement time can reveal a hidden pair",weight="bold",color=ink,size=17)
r=read("randtime-time")
for case,c,l in [("0",blue,"One hidden time"),("1",orange,"Three hidden times")]:
    q=[p for p in r if p["three"]==case]
    x=[float(p["t"]) for p in q]
    y=np.array([float(p["two"]) for p in q])
    ax.semilogy(x,np.maximum(y,1.e-18),label=l,lw=2.1,color=c)
for x in [-1.,0.,1.]:
    ax.axvline(x,ls=":",color=ink,lw=.85)
ax.set_ylabel("Probability of two in the chamber")
ax.set_ylim(1.e-16,1.)
ax.set_xlim(-2.2,3.5)
ax.set_xlabel("Time / twice the pulse width")
ax.set_title("Exact zeros at the selected times",pad=12)
ax.legend(fontsize=9,frameon=False,ncol=2,loc="upper center")
q=read("randtime-window")[2:]
x=[float(z["width"]) for z in q]
y=[float(z["gap"])*1.e6 for z in q]
ay.loglog(x,y,lw=2.5,marker="o",ms=5,color=green)
ay.axhline(20,ls=":",color=ink)
ay.text(.012,29,"Combined calibration allowance",size=10)
ay.plot(.25,y[x.index(.25)],"o",color=orange)
ay.annotate("Fixed test",xy=(.25,5.318),xytext=(.47,.42),arrowprops={"arrowstyle":"->","color":ink},size=10)
ay.set_ylabel("Extra coincidences per million launches")
ay.set_xlabel("Half-width of randomized timing range")
ay.set_ylim(.004,700)
ay.set_title("A small range can miss the signal",pad=12)
fig.savefig(ROOT/"randtime.png",dpi=180)
