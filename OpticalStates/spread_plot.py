"""42C. A calibrated lower bound and the cost of losing the reference."""
from common import read,style,ink,green,blue,orange,ROOT
import matplotlib.pyplot as plt
import numpy as np
style(plt)
fig,(ax,ay)=plt.subplots(1,2,figsize=(12.25,4.85))
fig.subplots_adjust(left=.085,right=.965,bottom=.19,top=.75,wspace=.30)
fig.text(.035,.91,"A guaranteed signal needs a clock and a frequency reference",
         fontsize=17,color=ink,weight="bold")
d=read("spread-width")
ax.loglog([float(p["DW"]) for p in d],[1.e6*float(p["score"]) for p in d],
          lw=2.6,color=green)
ax.axhline(20,ls=":",color=ink)
ax.text(1.52,29,"Combined bias allowance",fontsize=10)
ax.plot(1.,1.e6*float(read("spread-test")[0]["score"]),"o",color=orange)
ax.annotate("Fixed test",xy=(1,32.67),xytext=(.62,1.1),arrowprops={"arrowstyle":"->","color":ink})
ax.set_xlabel("Rms duration × rms angular bandwidth")
ax.set_ylabel("Score floor per million launches")
ax.set_title("The floor falls as the pulse spreads",pad=12)
ax.set_xlim(.5,20)
ax.set_xticks([.5,1,2,5,10,20],["½","1","2","5","10","20"])
d=read("spread-escape")
x=[float(p["offset"]) for p in d]
for key,c,label in [("delay",orange,"Shift in time"),("frequency",blue,"Shift in frequency")]:
    ay.semilogy(x,[float(p[key]) for p in d],color=c,marker="o",ms=5,lw=2.3,label=label)
ay.set_title("Fixed spread, drifting pulse center",pad=12)
ay.set_ylabel("Two stored given an incident pair")
ay.set_xlabel("Offset / respective calibration bound")
ay.legend(loc="lower left",fontsize=10,frameon=False)
ay.set_ylim(1.e-18,.2)
fig.savefig(ROOT/"spread.png",dpi=180)
