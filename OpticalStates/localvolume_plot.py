import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import style,blue,orange,green,gray,ROOT,read

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,4.5),layout="constrained")
r=read("localvolume-data")
T=np.array([float(x["split"]) for x in r]).reshape(4,3)
a.imshow(T,vmin=-1,vmax=1,cmap="RdBu",aspect="auto")
for i,j in np.ndindex(T.shape):
    a.text(j,i,f"{T[i,j]:+.3f}",color="white" if abs(T[i,j])>.62 else "#163546",ha="center",va="center",fontsize=13)
a.set(xticks=range(3),xticklabels=[f"R{j+1}" for j in range(3)],yticks=range(4),yticklabels=[f"P{i+1}" for i in range(4)],
      title="Hidden coordinate, twelve signed means",ylabel="Preparation",xlabel="Reader setting")
r=read("localvolume-interval")
for eta,c in [(1.,orange),(.9,green),(.8,blue)]:
    rows=[w for w in r if float(w["transmission"])==eta]
    b.plot([float(w["error"]) for w in rows],[float(w["minimum"]) for w in rows],color=c,label=f"{eta:.0%} transmission")
b.axhline(16/np.sqrt(27),ls="--",color=gray,label="Ball ceiling")
b.set(xlim=(0,.55),ylim=(-.1,6.7),title="How far is the table from a plane?",xlabel="Allowed error in each signed mean",ylabel="Smallest possible absolute determinant")
b.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"localvolume.png",dpi=180)
