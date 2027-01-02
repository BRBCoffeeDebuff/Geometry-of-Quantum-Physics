import matplotlib
matplotlib.use("Agg")
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT,style,read,blue,orange,green
style(plt)
rows=read("seenblank-data")
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.15),layout="constrained")
for tag,c,l in [("apart",orange,"Different exits"),("swap",blue,"75/25 exchange")]:
    q=[r for r in rows if r["case"]==tag]
    a.plot([float(r["A"]) for r in q],[float(r["visible"]) for r in q],lw=2,c=c,label=l)
a.scatter([.5],[float(rows[6]["visible"])],c=green,zorder=4)
a.annotate("0.0434 photons",(.5,float(rows[6]["visible"])),xytext=(.09,.37),color=green,arrowprops=dict(arrowstyle="->",color=green))
a.set(title="Only the collected modes count",xlabel="Squared response to each input phase",ylabel="Minimum visible photons on a blank",ylim=(-.035,1.55))
a.legend(frameon=False,loc="upper left",fontsize=9)
for tag,c,l in [("isometry",orange,"General quantum maps"),("held",blue,"Constructed optical channels")]:
    q=[r for r in rows if r["case"]==tag and float(r["blank"])<=4]
    b.scatter([float(r["visible"]) for r in q],[float(r["blank"]) for r in q],s=22,c=c,label=l,alpha=.72)
b.plot([0,4],[0,4],c=green,ls="--",lw=1,zorder=0)
b.set(title="Four probes and an independent blank",xlabel="Lower bound from response strengths",ylabel="Calculated blank photons",xlim=(-.1,4.1),ylim=(-.1,4.1))
b.legend(frameon=False,fontsize=9,loc="lower right")
fig.savefig(ROOT/"seenblank.png",dpi=180)
