"""44W. A prompt and a stored wave compared with a finite path."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,blue,orange,gray,green,ROOT
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.55))
rows=read("lineclock-data")
x=np.array([float(q["x"]) for q in rows])
for key,col,name in [("path",orange,"Two fixed paths"),("cavity",blue,"One resonance")]:
    p=np.array([float(q[key]) for q in rows])
    a.plot(x,p,lw=2.35,color=col,label=name)
    b.plot(x,[float(q["delay_"+key]) for q in rows],lw=2.35,color=col,label=name)
    for t in (-1,1):
        j=np.argmin(abs(x-t))
        a.scatter(t,p[j],color=green,zorder=4,s=36)
        b.scatter(t,float(rows[j]["delay_"+key]),color=col,zorder=4,s=36)
a.set(ylabel="First output power fraction",ylim=(-.04,1.055))
b.set(ylabel="Group delay × frequency unit",ylim=(0.,1.055))
a.set_title("Both devices sort the two frequencies",fontsize=11.5,weight="bold",loc="left")
b.set_title("Only one minimizes the endpoint sum",fontsize=11.5,weight="bold",loc="left")
a.legend(frameon=False,fontsize=9,loc="lower left")
b.text(-.95,.825,"Total 1.571",color=orange,fontsize=10)
b.text(1.05,.52,"Total 1",color=blue,fontsize=10)
for ax in (a,b):
    ax.set(xlabel="Detuning in units of Ω",xlim=(-1.8,1.8),xticks=np.arange(-1.5,2,.5))
    ax.grid(alpha=.14)
    for t in [-1,1]:
        ax.axvline(t,color=gray,lw=.9,alpha=.65,ls="--")
fig.tight_layout(pad=1.3,w_pad=2.1)
fig.savefig(ROOT/"lineclock.png",dpi=180)
