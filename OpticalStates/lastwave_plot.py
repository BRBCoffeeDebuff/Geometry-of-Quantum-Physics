"""44X. Deadline and derivative objectives with a weak long tail."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,style,blue,green,orange,gray,ROOT

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.55))
rows=read("lastwave-data")
x=np.array([float(r["x"]) for r in rows])
def series(k):
    return np.array([float(r[k]) for r in rows])
a.fill_between(x,100*(series("lo")-series("p")),100*(series("hi")-series("p")),color=blue,alpha=.26,label="Allowed by near deadline")
a.axhline(0,color=blue,lw=1,label="Shortest exit")
a.plot(x,100*(series("resonant")-series("p")),color=orange,lw=2,label="Least group delay")
a.set(xlabel="Detuning in units of Ω",ylabel="Difference from shortest exit (points)",ylim=(-8,7.6),xlim=(-1,1))
a.set_title("Different ways to minimize time",loc="left",fontsize=12,weight="bold")
a.legend(frameon=False,fontsize=9,loc="lower left")
w=read("lastwave-tail")
eps=[float(q["width"]) for q in w]
b.plot(eps,[abs(float(q["p"])-.8535533905932738) for q in w],"o-",color=orange,label="Error at the held-out tone")
b.plot(eps,[float(q["left_bad"]) for q in w],"s-",color=blue,label="Leakage at the low tone")
b.plot(eps,[float(q["right_bad"]) for q in w],"^-",color=green,label="Leakage at the high tone")
b.set(xscale="log",yscale="log",xlim=(.2,5.e-6),ylim=(1.e-11,3.),xlabel="Integrated squared tail (normalized)",ylabel="Absolute power error")
b.set_title("A weak tail can still change one tone",loc="left",fontsize=12,weight="bold")
b.legend(frameon=False,fontsize=9,loc="lower left")
for ax in (a,b):
    ax.grid(alpha=.14)
fig.tight_layout(pad=1.2,w_pad=2.3)
fig.savefig(ROOT/"lastwave.png",dpi=180)
