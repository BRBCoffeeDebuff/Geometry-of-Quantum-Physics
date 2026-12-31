"""29D. Where a perfect calibration grid can mislead."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT, read, style, ink, gray, green, orange, blue

style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(11.6,4.7),gridspec_kw={"width_ratios":[1,1.28]})
fig.subplots_adjust(left=.075,right=.974,top=.76,bottom=.16,wspace=.28)
fig.text(.03,.915,"Whole steps hide a phase ripple",size=19,weight="bold",color=ink)
fig.text(.03,.838,"The two plates give identical order fringes at every integer shift. One extra setting separates them.",color=gray)
q = np.linspace(-1,1,401)
a.plot(q,.90*q+1.20*np.sin(2*np.pi*q),color=orange,lw=2.3,label="With ripple")
a.plot(q,.90*q,color=blue,lw=2.3,label="Linear ramp")
a.set(xlabel="Position on the plate",ylabel="Phase for one vertical step  (rad)",xlim=(-1,1),ylim=(-2.2,2.2))
a.legend(frameon=False,fontsize=10,loc="upper left")
a.set_xticks(np.arange(-1,1.1,.5))
rows=read("order-data")
for mode,color in [("ripple",orange), ("linear",blue)]:
    pairs=[(float(r["x"]),float(r["dark"])) for r in rows if r["plate"]==mode and float(r["y"])==1]
    b.plot(*zip(*pairs),color=color,lw=2.5)
b.scatter(np.arange(-2,3),np.zeros(5),color=ink,s=38,zorder=3)
b.text(-1.45,.037,"Calibration",color=ink,size=10,ha="center")
held = float(read("order-cost")[0]["model_dark"])
b.annotate(f"{held:.2%} at a half step",xy=(.5,held),xytext=(.03,.609),
           ha="center",va="center",color=orange,weight="bold",
           arrowprops=dict(arrowstyle="-",color=orange))
b.scatter([.5],[held],s=52,c=orange,zorder=3)
b.set(xlim=(-2.06,2.06),ylim=(-.03,.66),xlabel="Horizontal shift",ylabel="Dark output after phase correction")
b.set_xticks(np.arange(-2,2.01,.5))
b.set_yticks(np.arange(0,.61,.10),[f"{i}%" for i in range(0,61,10)])
for ax in (a,b):
    ax.grid(axis="y",alpha=.13)
fig.savefig(ROOT/"order.png",dpi=180)
