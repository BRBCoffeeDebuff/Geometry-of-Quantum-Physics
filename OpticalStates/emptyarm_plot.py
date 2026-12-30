"""A shared shift hides in a relative turn."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import read,style,blue,orange,gray,green,ROOT
style(plt)
fig,(ax,bx)=plt.subplots(1,2,figsize=(10.7,3.8),layout="constrained")
x=np.linspace(0,1,501)
ax.plot(x,100*np.sin(np.pi*x)**2,c=blue,lw=2,label="One path vs bypass")
ax.plot(x,np.zeros_like(x),color=orange,lw=2,label="Path vs reference")
ax.set(xlabel="Shift common to every order",ylabel="Dark output (%)",title="When both paths shift together",xlim=(0,1),ylim=(-4,107))
ax.legend(frameon=False,fontsize=9,loc="center")
v=read("emptyarm-tail")
for a,c in [(0,blue),(.002,green),(.006,orange),(.01,gray)]:
    rows=[s for s in v if float(s["mean_bound"])==a]
    bx.plot([100*float(s["bad"]) for s in rows],[100*float(s["dark"]) for s in rows],
            color=c,lw=2,label=f"Blank ≤ {a}")
bx.set(xlabel="Launches ≥ 0.1 from an integer (%)",ylabel="Minimum relative dark rate (%)",
       title="What a nearly empty path certifies",xlim=(0,50),ylim=(-.1,5))
bx.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"emptyarm.png",dpi=180)
