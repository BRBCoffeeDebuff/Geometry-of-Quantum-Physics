"""45W. A logical counterexample and a separate optical control."""
import matplotlib.pyplot as plt
import numpy as np
from common import style,ROOT,read,blue,green,orange,gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.7,4.55))
data=read("branchreturn-data")
t=[float(r["angle"])/np.pi for r in data]
for name,col,label,sty in [("upper",green,"Bound using actual returns","--"),
                           ("ideal",orange,"Pure branch limit",":"),
                           ("return_pair",blue,"Pair overlap","-")]:
    a.plot(t,[float(r[name]) for r in data],lw=2.4,c=col,ls=sty,label=label)
a.set(xlim=(0,2),ylim=(0,1.07),xlabel="Phase difference (units of π)",ylabel="Return probability")
a.legend(frameon=False,loc="upper center",ncol=2,fontsize=9)
a.set_title("A repeatable record can violate the ideal limit",fontsize=12,weight="bold",loc="left")
p=np.linspace(0,1,301)
b.plot(p,(1-p)**2+p**2,c=blue,lw=2.4,label="Group preserved")
b.plot(p,(1-p)**2+p**2/2,c=orange,lw=2.4,label="Individual paths recorded")
b.plot([.8,.8],[.36,.68],ls="--",c=gray)
b.scatter([.8,.8],[.36,.68],s=45,color=[orange,blue],zorder=5)
b.text(.82,.506,"0.32",color=gray)
b.set(xlim=(0,1),ylim=(0,1.04),xlabel="Probability of the first group",ylabel="Total chance of returning")
b.legend(frameon=False,loc="lower left",fontsize=9.5)
b.set_title("A three-path optical control",fontsize=12,weight="bold",loc="left")
for ax in (a,b):
    ax.grid(alpha=.14)
fig.tight_layout(pad=1.25,w_pad=2)
fig.savefig(ROOT/"branchreturn.png",dpi=180)
