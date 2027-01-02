import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,blue,green,orange,gray
style(plt)
D=read("tworules-data")
L=read("tworules-library")
names=["trine","tetra","skew","axes"]
titles=["Trine","Tetrahedron","Skew tetrahedron","Three axes + fourth"]
fig,(a,b)=plt.subplots(1,2,figsize=(12,4.2),layout="constrained")
prev=np.zeros(4)
for key,c,label in [("binary",blue,"Two labels"),("rank",green,"Four labels"),("fixed",gray,"Fixed")]:
    w=np.array([sum(float(r["weight"]) for r in L if r["kind"]==key and r["name"]==x and r["vector"]=="0") for x in names])
    a.barh(np.arange(4),w,left=prev,color=c,label=label,height=.55)
    prev+=w
a.set(xlim=(0,1),yticks=np.arange(4),yticklabels=titles,title="Four working recipes",xlabel="Chance of choosing each rule")
a.invert_yaxis()
a.legend(frameon=False,ncol=3,loc="upper center",bbox_to_anchor=(.5,-.18),fontsize=9)
for key,c in zip(names,[blue,orange,green,gray]):
    t=[r for r in D if r["case"]=="heldout" and r["name"]==key]
    b.scatter([float(r["reference"]) for r in t],[(float(r["value"])-float(r["reference"]))/float(r["se"]) for r in t],
              s=20,color=c,alpha=.74)
b.axhline(0,lw=1,color=gray)
b.set(xlabel="Target probability on a fresh input",ylabel="Error in standard errors",title="Direct simulation on unseen directions",ylim=(-4,4))
fig.savefig(ROOT/"tworules.png",dpi=180)
