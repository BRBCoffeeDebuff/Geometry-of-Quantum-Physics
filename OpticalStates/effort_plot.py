"""39R. Extra signals and early coupling reduce the meter's outgoing energy."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,style,read,blue,orange,green,gray
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.4,5.85),gridspec_kw={"width_ratios":[1,1.05]})
fig.subplots_adjust(top=.736,bottom=.224,left=.074,right=.955,wspace=.43)
fig.text(.038,.906,"Why a little more precision can cost so much",fontsize=19,weight="bold")
fig.text(.038,.832,"A pointer can reduce its reading noise by pushing harder on the field. Changing the observation time can save much more energy.",color=gray)
rows=read("effort-data")
x=[float(r["energy"]) for r in rows]
for k,c,name in [("information",blue,"Optimized weight"),("polynomial",orange,"Simple cubic")]:
    a.plot(x,[100*float(r[k]) for r in rows],lw=2.4,color=c,label=name)
a.axhline(100/(2*np.log(2)),color=gray,ls="--",lw=1.1)
a.text(.013,75,"Ideal interval limit",fontsize=10,color=gray)
a.set(xlim=(.01,1e4),ylim=(0,83),xscale="log",xlabel="Energy sent into the line  (ℏ / τ)",ylabel="Full-mode information retained (%)")
a.legend(loc="lower right",frameon=False,fontsize=10)
a.set_title("Listening during the pulse",pad=12,weight="bold",fontsize=12)
z=read("effort-bounds")
for j,key in enumerate(["15-0","16-0","20-0","15-0.25","15-4"]):
    lo,hi=[float(r["cost"]) for r in z if r["id"].startswith(key+"-")]
    color=blue if j<3 else green
    b.plot([3,hi],[4-j]*2,color=color,lw=3,alpha=.37)
    b.scatter(np.sqrt(lo*hi),4-j,s=55,color=color)
    b.text(hi*1.23,4-j,f"{lo:g} to {hi:g}",va="center",fontsize=10,color=color,weight="bold")
b.set(xscale="log",xlim=(3,2.2e4),ylim=(-.55,4.55),yticks=[4,3,2,1,0],
      yticklabels=["15 signals","16 signals","20 signals","15, start ¼ early","15, start 4 early"],xlabel="Energy required  (ℏ / τ)")
b.set_title("At the same precision target",pad=12,weight="bold",fontsize=12)
b.tick_params(axis="y",length=0,labelsize=10)
fig.text(.038,.055,"τ is the pulse duration. The bounds count mean energy radiated on a blank. They exclude the signal, the final record and other apparatus costs.",fontsize=10,color=gray)
fig.savefig(ROOT/"effort.png",dpi=180)
