"""42T. Power cost and a two-frequency measurement."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,ink,blue,green,orange,gray

style(plt)
fig,(ax,ay)=plt.subplots(1,2,figsize=(12,4.9))
fig.subplots_adjust(left=.073,right=.974,bottom=.17,top=.77,wspace=.30)
fig.text(.043,.91,"The same power can hide different correlations",fontsize=18,color=ink,weight="bold")
f=np.linspace(0,10,301)
ax.plot(f,6.62607015e-1*f**2/4,color=blue,lw=2.5,label="At source")
ax.plot(f,6.62607015e-1*f**2/8,color=gray,lw=2,label="Half transmission")
ax.plot(f,6.62607015e-1*25/4*np.log1p((f/5)**2),color=green,lw=2,label="5 GHz roll-off")
ax.legend(frameon=False,loc="upper left",fontsize=10)
ax.set_xlim(0,10)
ax.set_ylim(0,18)
ax.set_xlabel("Upper frequency in GHz")
ax.set_ylabel("Power above vacuum in fW")
ax.set_title("One channel from zero frequency",fontsize=12,pad=11)
r=[d for d in read("bandpairs-length") if d["jump"]=="5"]
for name,label,col in [("common","Shared pairs",orange),("independent","Independent pairs",blue),("gaussian","Gaussian",gray)]:
    ay.semilogx([int(d["n"]) for d in r],[float(d[name]) for d in r],base=2,marker="o",lw=2.3,
                color=col,label=label,ms=5)
ay.set_xticks([1,2,4,8,16,32,64],list("1248")+["16","32","64"])
ay.set_xlabel("Period in ns at fixed 1 and 2 GHz")
ay.set_ylabel("Mean product of cosine scores")
ay.set_title("Two readings at 90% efficiency",fontsize=12,pad=11)
ay.set_ylim(.14,.28)
ay.legend(frameon=False,loc="upper right",fontsize=10)
fig.savefig(ROOT/"bandpairs.png",dpi=180)
