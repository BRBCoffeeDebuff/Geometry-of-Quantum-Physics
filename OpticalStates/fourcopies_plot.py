"""45A. Same path order, different phase dependence."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,blue,orange,gray,green,ROOT

style(plt)
rows=read("fourcopies-data")
def get(k):
    return np.array([float(q[k]) for q in rows])

fig,(a,b)=plt.subplots(1,2,figsize=(11,4.5))
x=get("angle")*180/np.pi
a.plot(x,get("one"),color=blue,lw=2.3,label="Ordinary, one or four")
a.plot(x,get("triple"),color=orange,lw=1.6,ls="--",label="Triple phase, one")
a.plot(x,get("copies"),color=orange,lw=2,label="Triple phase, four")
a.set(xlabel="Common arm phase (degrees)",ylabel="Selected event probability",xticks=[-180,-90,0,90,180],xlim=(-180,180),ylim=(-.02,.85))
a.set_title("Blocking tests accept both rules",loc="left",weight="bold",fontsize=12)
a.legend(frameon=False,fontsize=9,loc="upper center")
w=read("fourcopies-alias")
b.loglog([float(q["limit"]) for q in w],[float(q["pair_error"]) for q in w],"o-",color=green,label="Smallest replacement error")
b.axhline(1/9,color=gray,ls="--",label="RMS difference from ordinary pair")
b.set(xlabel="Largest phase multiple searched",ylabel="Absolute probability difference",ylim=(5e-7,3))
b.set_title("High harmonics can hide",loc="left",weight="bold",fontsize=12)
b.legend(frameon=False,fontsize=9,loc="upper right")
for ax in (a,b):
    ax.grid(alpha=.15)
fig.tight_layout(pad=1.2,w_pad=2)
fig.savefig(ROOT/"fourcopies.png",dpi=180)
