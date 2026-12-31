"""Finite calibration and the danger of a binary detector."""
from common import read,ROOT,style,blue,orange,gray,ink,green
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.2,4.9))
fig.subplots_adjust(left=.07,right=.97,top=.74,bottom=.18,wspace=.29)
fig.text(.07,.906,"A finite band bounds the effect of unseen high energies",weight="bold",size=17)
fig.text(.07,.822,"Bound the chance of one report from high grades, even with arbitrary collection above the calibrated band.",color=gray)
r=read("finiteband-data")
x=np.array([int(v["last"]) for v in r])
y=np.array([float(v["high_grade_cap"]) for v in r])
a.plot(x,y,color=blue,lw=2.6)
a.axhline(float(r[-1]["last_used"]),color=orange,ls="--",lw=1.5)
a.axvline(384,color=gray,ls=":")
a.scatter(384,y[384-128],color=blue,zorder=3)
a.text(186,.764,"Required ceiling  74.94%",color=orange)
a.annotate("384 modes suffice",(384,.74046),xytext=(310,.922),color=blue,
           arrowprops=dict(arrowstyle="->",color=blue))
a.set(xlabel="Highest calibrated harmonic",ylabel="High-grade single probability cap",xlim=(160,512),ylim=(.63,1.05))
r=read("finiteband-stress")
for col,key,label in [(blue,"all_one","One counted"),(orange,"binary","Any count")]:
    sel=[s for s in r if s["profile"]=="open"]
    b.plot([int(s["grade"]) for s in sel],[float(s[key]) for s in sel],"o-",color=col,lw=2,label=label)
b.set(xlabel="Input energy in steps",ylabel="Probability with the upper modes open",ylim=(0,1.07))
b.legend(frameon=False,loc="center right")
for ax in (a,b):
    ax.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
fig.savefig(ROOT/"finiteband.png",dpi=180)
