"""44Y. How much does a perfect comb fix?"""
import matplotlib.pyplot as plt
import numpy as np
from common import read,style,blue,green,orange,gray,ROOT

style(plt)
rows=read("teeth-data")
def get(k):
    return np.array([float(r[k]) for r in rows])

fig,(a,b)=plt.subplots(1,2,figsize=(11,4.4))
x=get("x")
for k,c in zip(("","1","2"),(blue,orange,green)):
    a.plot(x,get("p"+k),color=c,lw=2,label="Port "+(k or "0"))
    b.plot(x,100*(get("q"+k)-get("p"+k)),color=c,lw=2,label="Port "+(k or "0"))
for ax in (a,b):
    ax.grid(alpha=.15)
    ax.set(xlim=(-1,3),xticks=np.arange(-1,4),xlabel="Tone number (one step = Ω)")
    ax.axvline(.5,color=gray,ls=":",lw=1)
a.set(ylabel="Power fraction",ylim=(-.06,1.22))
a.legend(loc="upper center",frameon=False,ncol=3,fontsize=9)
a.set_title("Before one beat period has elapsed",loc="left",fontsize=12,weight="bold")
b.set_title("What can change at one full period?",loc="left",fontsize=12,weight="bold")
b.set(ylabel="Change in power (percentage points)",ylim=(-14,14))
b.annotate("+11.11",(.5,100/9),xytext=(0,5),textcoords="offset points",ha="center",color=orange)
b.annotate("−11.11",(.5,-100/9),xytext=(0,-14),textcoords="offset points",ha="center",color=blue)
fig.tight_layout(pad=1.2,w_pad=1.8)
fig.savefig(ROOT/"teeth.png",dpi=180)
