"""42D. Why a pair can evade every static one-pole setting."""
import numpy as np
import matplotlib.pyplot as plt
from common import style,read,ink,orange,blue,green,ROOT
from earlychirp import pulse

style(plt)
fig,(ax,ay)=plt.subplots(1,2,figsize=(12,4.85))
fig.subplots_adjust(left=.08,right=.97,bottom=.18,top=.75,wspace=.29)
fig.text(.035,.91,"A chamber has to keep the first photon while catching the second",
         fontsize=16.5,color=ink,weight="bold")
x=np.linspace(-.25,.25,301)
for j,c in enumerate([blue,orange]):
    t=x+(-.5 if j==0 else .5)
    y=.5+x if j==0 else np.full(len(x),-.5)
    w=.11*pulse(x)/max(pulse(x))
    ax.fill_between(t,y-w,y+w,color=c,alpha=.22)
    ax.plot(t,y,lw=2.5,color=c)
ax.annotate("Swept pitch",(-.48,.55),xytext=(-.23,.72),color=blue)
ax.annotate("Fixed pitch",(.43,-.45),xytext=(.24,-.25),color=orange)
ax.set_ylim(-.9,1.0)
ax.set_xlim(-.9,.9)
ax.set_yticks([-.5,0,.5])
ax.set_ylabel("Pitch offset / bandwidth")
ax.set_xlabel("Time / duration bound")
ax.set_title("Two separate arrival windows",pad=14)
for case,label,col in [("flat","Two fixed pitches",orange),("reverse","Swept pitch last",green),
                       ("chirp","Swept pitch first",blue)]:
    rows=[v for v in read("earlychirp-data") if v["case"]==case]
    ay.loglog([float(v["L"]) for v in rows],[float(v["reference"]) for v in rows],
              color=col,lw=2,ls="--" if case=="reverse" else "-",marker="o" if case!="reverse" else "x",
              ms=5,label=label)
ay.set_xticks([32,128,512,2048],["32","128","512","2,048"])
ay.legend(loc="lower left",fontsize=9,frameon=False)
ay.set_ylim(7.e-10,.004)
ay.set_xlabel("Duration × bandwidth")
ay.set_ylabel("Double storage probability")
ay.set_title("Receiver aimed at the early pitch",pad=14)
fig.savefig(ROOT/"earlychirp.png",dpi=180)
