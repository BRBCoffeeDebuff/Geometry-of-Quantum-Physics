import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
import numpy as np
from common import style,blue,orange,green,gray,ink,read,ROOT

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,4.7),layout="constrained")
a.set(xlim=(-.75,6.85),ylim=(-.7,3.48),title="One message, two possible moves")
a.axis("off")
for k,r in enumerate([1,1,2,2,2,1,1]):
    for j in (0,1):
        a.text(k,2.2*j,str(k),ha="center",va="center",color=ink)
        for x in np.linspace(-(r-1)*.10,(r-1)*.10,r):
            a.scatter(k+x,2.2*j+(.31 if j else -.31),s=46,color=green)
    for dest,c in [(k+2,blue),(k-1,orange)]:
        if 0<=dest<7:
            a.add_patch(FancyArrowPatch((k,2.2),(dest,0),arrowstyle="-|>",lw=1.55,
                       color=c,mutation_scale=12,shrinkA=10,shrinkB=10))
a.text(3,3.03,"Dots count available states at each energy",ha="center",color=green)
a.text(1.7,1.12,"Vacuum",ha="center",color=blue,bbox=dict(facecolor="white",edgecolor="none",pad=1))
a.text(4.9,1.12,"One photon",ha="center",color=orange,bbox=dict(facecolor="white",edgecolor="none",pad=1))
q=read("tetraflow-controls")
for i,(name,c) in enumerate([("54P",gray),("54Q",green)]):
    rows=[t for t in q if t["model"]==name]
    b.bar(np.arange(1,4)+.17*(2*i-1),[float(t["joint"]) for t in rows],
          width=.34,color=c,label="Three modes" if not i else "Two modes")
b.set(xticks=[1,2,3],ylim=(0,1.25),ylabel="Joint success probability",xlabel="Mode given a half-turn",title="A phase check separates the devices")
b.legend(frameon=False,ncol=2,fontsize=9,loc="upper center")
fig.savefig(ROOT/"tetraflow.png",dpi=180)
