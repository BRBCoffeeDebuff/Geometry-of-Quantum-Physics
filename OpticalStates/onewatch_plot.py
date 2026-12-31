"""45U. A saturating calibration can control an unbounded brightness distribution."""
import numpy as np
import matplotlib.pyplot as plt
from common import style,ROOT,read,blue,green,orange,gray
from onewatch import sweep
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,4.5))
x=np.linspace(0,27,901)
r,c,*_=sweep(x)
a.plot(x,r-c,color=blue,lw=2.1,label="Ideal independent turns")
a.plot(x,.501+.55*(1-np.exp(-.09*x)),color=green,lw=2.3,label="Bound with monitor")
a.legend(frameon=False,fontsize=10,loc="lower right")
a.set(xlabel="Incoming action in calibrated units",ylabel="Full rate minus doubles",xlim=(0,27),ylim=(.46,1.045))
a.set_title("What bright pulses cost on the monitor",loc="left",fontsize=12,weight="bold")
data={r["case"]:float(r["score"]) for r in read("onewatch-data")}
names=["coherent_3.8","threshold_5.74","upper_eff","bypass_5.74"]
y=np.arange(len(names))[::-1]
b.barh(y,[data[n] for n in names],height=.53,color=[blue,blue,green,orange])
b.axvline(.502,color=gray,ls="--",lw=1.8)
b.text(.516,2.66,"Model limit",color=gray,fontsize=9.5)
b.set(xlim=(0,.845),yticks=y,yticklabels=["Laser, 3.8","Thresholds, 5.74","Photon + 1% pairs","Monitor bypassed"],xlabel="Full rate − doubles − 0.55 × monitor rate")
b.set_title("Why the extra route must be trusted",loc="left",fontsize=12,weight="bold")
for ax in (a,b):
    ax.grid(axis="x",alpha=.13)
fig.tight_layout(pad=1.15,w_pad=2)
fig.savefig(ROOT/"onewatch.png",dpi=180)
