"""45R. The three-input calibration and a nonadditive vacuum response."""
import numpy as np
import matplotlib.pyplot as plt
from common import style,ROOT,blue,green,orange,gray
from vacuumtest import geom,lower

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,4.65))
x=np.linspace(2.8,4.4,241)
a.axhline(.75,color=gray,lw=1,ls="--")
a.plot(x,[geom(z)[4] for z in x],c=blue,lw=2.4,label="Original pulses")
a.plot(x,[geom(z)[5] for z in x],c=green,lw=2.4,label="Vacuum removed")
a.axvspan(3.79,3.81,color=orange,alpha=.3)
a.text(2.86,.7518,"Proof threshold",color=gray,fontsize=10)
a.scatter([3.8,3.8],geom(3.8)[4:],color=[blue,green],s=40,zorder=5)
a.legend(frameon=False,fontsize=10)
a.set(xlabel="Full action in calibrated units",ylabel="Squared overlap",xlim=(2.8,4.4),ylim=(.66,.84))
a.set_title("Removing the common vacuum component",loc="left",fontsize=12,weight="bold")
d=np.linspace(0,np.sqrt(.01),300)**2
for rate,color,name in [(.8,green,"80% full rate"),(.769,blue,"76.9% full rate")]:
    b.plot(100*d,[100*lower(rate,q) for q in d],lw=2.4,color=color,label=name)
b.scatter([.83],[100*lower(.769,.0083)],color=blue,s=44)
b.axhline(.335969,color=orange,ls="--",lw=1.5,label="Photon with 1% pairs")
b.set(xlabel="Average vacuum click rate (%)",ylabel="Lower bound on doubles (%)",xlim=(0,1),ylim=(0,7.9))
b.set_title("Even a small dark rate matters",loc="left",fontsize=12,weight="bold")
b.legend(frameon=False,fontsize=9.5)
for ax in (a,b):
    ax.grid(alpha=.14)
fig.tight_layout(pad=1.25,w_pad=2)
fig.savefig(ROOT/"vacuumtest.png",dpi=180)
