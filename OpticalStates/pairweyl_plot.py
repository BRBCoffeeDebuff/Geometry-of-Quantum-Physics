"""42R. A compact phase and the conjugate probe."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,ink,blue,green,orange,gray

style(plt)
fig,(ax,ay)=plt.subplots(1,2,figsize=(12,4.85))
fig.subplots_adjust(left=.07,right=.975,bottom=.19,top=.76,wspace=.31)
fig.text(.04,.91,"A classical pair of times fails the two-quadrature test",fontsize=17,color=ink,weight="bold")
x=np.linspace(-38,38,4000)
R=12.
def bump(y):
    return np.clip(1-np.log(np.maximum(1.,abs(y)))/np.log(R),0,1)
ramp=lambda y:np.clip(.5+.5*y,0,1)
ax.plot(x,ramp(x+2*R)-ramp(x-2*R),c=blue,lw=2.3,label="One turn and back")
ax.plot(x,bump(x+2*R)-bump(x-2*R),c=orange,lw=2.3,label="Opposite weights")
ax.axhline(0,lw=.7,c=gray,ls=":")
ax.set_title("The general proof uses two finite windows",fontsize=11.5,pad=12)
ax.set_ylabel("Test profiles, each scaled to peak one")
ax.set_xlabel("Time in ramp half-widths")
ax.set_ylim(-1.18,1.23)
ax.legend(frameon=False,fontsize=9,loc="lower left")
rows=read("pairweyl-loss")
for a,c in [(1,blue),(6,orange),(12,green)]:
    r=[v for v in rows if v["size"]==str(a)]
    ay.plot([float(d["eta"]) for d in r],[float(d["mean"]) for d in r],
            lw=2,color=c,label=f"Pair size {a}",marker="o",ms=4)
z=float(read("pairweyl-test")[0]["quantum_bound"])
ay.axhline(z,c=ink,ls="--")
ay.text(.015,z+.022,"Quantum upper bound",fontsize=9,color=ink)
ay.set_xlim(-.025,1.025)
ay.set_ylim(.41,.96)
ay.set_title("A single mode with two possible settings",fontsize=11.5,pad=12)
ay.set_xlabel("Readout efficiency")
ay.set_ylabel("Mean cosine score")
ay.legend(frameon=False,fontsize=9,loc="upper left")
fig.savefig(ROOT/"pairweyl.png",dpi=180)
