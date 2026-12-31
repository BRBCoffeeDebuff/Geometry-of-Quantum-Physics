"""42A. What one-mode occupation leaves out."""
import numpy as np
import matplotlib.pyplot as plt
from common import style,read,ink,orange,blue,ROOT
style(plt)
fig,(ax,ay)=plt.subplots(1,2,figsize=(12,4.9))
fig.subplots_adjust(left=.08,right=.97,bottom=.2,top=.74,wspace=.27)
fig.text(.024,.91,"One photon or sometimes two?",color=ink,weight="bold",size=18)
r=[q for q in read("pairblind-data") if float(q["b"])==.2]
for key,color,ls,label in [("A1",blue,"-","One every time"),("B1",orange,"--","Empty or two")]:
    ax.plot([float(q["a"]) for q in r],[float(q[key])*100 for q in r],color=color,ls=ls,
         label=label,lw=2.7)
ax.legend(loc="upper center",frameon=False,ncol=2,fontsize=10)
ax.set_ylim(0,ax.get_ylim()[1]*1.25)
ax.set_title("One chamber sees the same curve",pad=13)
ax.set_xlabel("Pitch at decay rate 0.2")
ax.set_ylabel("One stored excitation (%)")
r=[q for q in read("pairblind-clicks") if q["T"]=="inf"]
for j,(row,col) in enumerate(zip(r[:2],[blue,orange])):
    bars=ay.bar(np.arange(4)+.17*(j-.5)*2,[100*float(row[n]) for n in ["p00","p10","p01","p11"]],
              width=.32,color=col)
    ay.bar_label(bars,labels=[f"{b.get_height():.1f}" if b.get_height()>1 else "0.065"
                        for b in bars],size=9.5,padding=3,color=ink)
ay.set_title("Two broadband counters separate them",pad=13)
ay.set_xticks(range(4),["Neither","Left only","Right only","Both"])
ay.set_ylabel("Launches (%)")
ay.set_ylim(0,64)
ay.set_xlabel("Record in the same trigger window")
fig.savefig(ROOT/"pairblind.png",dpi=180)
