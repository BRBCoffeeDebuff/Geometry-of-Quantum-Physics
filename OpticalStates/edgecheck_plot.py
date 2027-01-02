import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,blue,orange,green,gray
style(plt)
D=[r for r in read("edgecheck-data") if r["lam"]=="1"]
fig,ax=plt.subplots(1,2,figsize=(10,4.2),layout="constrained")
t=np.arange(64)
for key,c,ls,lab in [("quantum",blue,"-","Reference"),("imitator",orange,"--","Last sign only")]:
    ax[0].plot(t,np.exp(-t/64),color=c,ls=ls,lw=3 if key=="quantum" else 2,label=lab)
ax[0].set(title="Mean phase contrast agrees",xlabel="Number of earlier reports",ylabel="Phase contrast",ylim=(0,1.08))
ax[0].legend(frameon=False,loc="lower left")
ax[1].plot([int(r["bins"]) for r in D],[float(r["dark_controller"]) for r in D],color=orange,lw=2,marker="o",ms=4)
ax[1].axhline(0,color=blue,lw=2)
ax[1].set(xscale="log",title="The matched dark port exposes the copy",xlabel="Time bins",ylabel="Mean fraction at the dark port",ylim=(-.01,.285))
ax[1].set_xticks([2,8,32,128,512],["2","8","32","128","512"])
for a in ax:a.grid(alpha=.16)
fig.savefig(ROOT/"edgecheck.png",dpi=155)
