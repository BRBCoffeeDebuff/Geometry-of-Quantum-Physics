"""44M. Average error need not control exceptional records."""
import matplotlib.pyplot as plt
from common import read,style,blue,orange,green,ROOT
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(10.6,4.05))
for mode,color,lab in [("weak",blue,"Weak extra clue"),("rare",orange,"Occasional full clue")]:
    r=[z for z in read("lean-data") if z["mode"]==mode and float(z["h"])>0]
    for ax,k in [(a,"tv"),(b,"worst")]:
        ax.loglog([float(z["nats"]) for z in r],[float(z[k]) for z in r],
                ".-",color=color,label=lab,lw=2.1,ms=8)
a.set_title("Average change in the posterior",weight="bold",fontsize=12,loc="left")
b.set_title("Worst change for one record",weight="bold",fontsize=12,loc="left")
for ax in (a,b):
    ax.set(xlabel="Excess information (nats)",ylabel="Total variation",ylim=(.0002,1.))
    ax.grid(alpha=.16)
a.legend(frameon=False,fontsize=9)
fig.tight_layout(w_pad=2)
fig.savefig(ROOT/"lean.png",dpi=180)
