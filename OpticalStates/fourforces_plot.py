import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,blue,green,orange,gray
style(plt)
D=read("fourforces-data")
fig,(a,b)=plt.subplots(1,2,figsize=(12,4.5),layout="constrained")
w=np.array([[float(u["value"]),float(u["reference"])] for u in D if u["case"]=="diagram"])
a.add_patch(plt.Circle([0,0],1/np.sqrt(3),color=blue,alpha=.16))
a.add_patch(plt.Circle([0,0],1/np.sqrt(3),ec=blue,lw=1,fill=False))
a.plot(*np.vstack([w,w[0]]).T,color=orange,lw=2,marker="o")
a.plot(0,0,"o",color=gray)
for x,y in zip(w,np.roll(w,1,axis=0)):
    d=y-x
    p=x-(x@d)/(d@d)*d
    a.plot([0,p[0]],[0,p[1]],ls=":",lw=2,color=green)
a.set_aspect("equal")
a.set_title("All three sides must enter the disk")
a.axis("off")
u=[r for r in D if r["case"]=="limit"]
for k,c,label in [("value",blue,"Separating pair"),("reference",orange,"Other two directions")]:
    b.plot([float(r["other"]) for r in u],[float(r[k]) for r in u],color=c,lw=2.2,label=label)
b.axhline(np.sqrt(3)/2,color=green,ls="--",lw=2,label="Triangle limit")
b.set(title="Approaching a three-point configuration",xlabel="Half the spacing of the separating pair",
      ylabel="Component along its own direction",xlim=(.84,0),ylim=(.85,1.03))
b.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"fourforces.png",dpi=180)
