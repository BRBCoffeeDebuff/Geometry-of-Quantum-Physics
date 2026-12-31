"""44N. Noise reduces the information needed to reproduce a response."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,style,blue,orange,green,gray,ROOT
from contrastcost import params,info
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.2,4.25))
for d,col,lab in [(2,orange,"Circle"),(3,blue,"Sphere")]:
    t=next(float(r["visibility"]) for r in read("contrastcost-threshold") if int(r["d"])==d)
    u=np.linspace(0,1,201)
    a.plot(u,[info(d,g) for g in u],color=col,lw=2.3,label=lab)
    a.scatter(t,1,color=col,s=34,zorder=4)
a.axhline(1,color=gray,ls="--",lw=1)
a.set(xlabel="Visibility",ylabel="Minimum mutual information (bits)",xlim=(0,1),ylim=(-.03,1.33))
a.set_title("When does one bit fall short?",weight="bold",fontsize=12,loc="left")
a.legend(frameon=False)
for g,col in [(0.,gray),(.5,green),(.95,blue),(1.,orange)]:
    t=np.linspace(-1,1,401)
    aa,bb,_=params(3,g)
    b.plot(t,np.hypot(bb,aa*t)+aa*t,lw=2.4,color=col,label=f"{g:.0%}")
b.set(xlabel="Alignment with the recorded pole",ylabel="Density relative to uniform",xlim=(-1,1),ylim=(-.05,4.1))
b.set_title("Noise admits the opposite side too",weight="bold",fontsize=12,loc="left")
b.legend(frameon=False,ncol=2,loc="upper left",fontsize=9)
for ax in (a,b):ax.grid(alpha=.13)
fig.tight_layout(w_pad=2.4)
fig.savefig(ROOT/"contrastcost.png",dpi=180)
