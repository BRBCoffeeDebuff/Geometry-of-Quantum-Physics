"""46B. The false single-probe match and its failure on two copies."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,style,ROOT,blue,orange,gray,green,ink
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.7,4.55))
t=read("emptyrow-root")[0]["t"]
rows=[r for r in read("emptyrow-data") if r["u"]==t][:65]
for k,name,col in [("fake","False table",orange),("occupied","Ideal output",blue),("diagonal","Diagonal control",green)]:
    a.plot([float(r["angle"])/np.pi for r in rows],[float(r[k]) for r in rows],color=col,lw=2.5,label=name)
a.set_xticks([0,.25,.5,.75,1],["0","π/4","π/2","3π/4","π"])
a.set(xlim=(0,1),ylim=(0,.66),xlabel="Reference phase",ylabel="Match per occupied output")
a.legend(loc="upper center",fontsize=9.5,ncol=2,frameon=False)
a.set_title("The original match agrees exactly",loc="left",weight="bold",fontsize=12)
rows=[r for r in read("emptyrow-controls") if r["case"]=="formal"]
b.axhspan(-.25,0,color=orange,alpha=.10)
b.axhline(0,color=gray)
for k,name,col in [("one_each","Exactly one count at each port",orange),("threshold","Both ports click",blue)]:
    b.plot([float(r["eta"]) for r in rows],[float(r[k]) for r in rows],marker="o",ls="--",lw=1.7,color=col,label=name)
b.set(xlim=(.42,1.03),ylim=(-.245,.079),xlabel="Counting efficiency",ylabel="Required probability")
b.legend(loc="upper center",fontsize=9.5,frameon=False)
b.text(.46,-.197,"Impossible for\nphysical events",color=orange,fontsize=11)
b.set_title("Two copies expose the false table",loc="left",weight="bold",fontsize=12)
for ax in (a,b):
    ax.grid(alpha=.13)
fig.tight_layout(pad=1.45,w_pad=2)
fig.savefig(ROOT/"emptyrow.png",dpi=180)
