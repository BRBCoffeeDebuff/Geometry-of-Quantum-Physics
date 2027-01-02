"""49N. Three independent choices of neighborhood and their shared reserve."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,style,read,orange,green,blue,gray
style(plt)
fig,axs=plt.subplots(1,3,figsize=(11.1,4.4),layout="constrained")
labs=["0°","+60°","−60°"]
r=read("threeregions-data")
for k,a in enumerate(axs):
    p=np.array([float(x["minus"]) for x in r if x["case"]=="0" and int(x["h"][-1])==k]).reshape(3,3)
    a.imshow(p,cmap="Blues",vmin=0,vmax=.09)
    for (i,j),v in np.ndenumerate(p):
        a.text(j,i,"dark" if v==0 else f"{100*v:.2f}%",ha="center",va="center",
               color=orange if v==0 else ("white" if v>.05 else gray),weight="bold" if v==0 else "normal")
    a.set(xticks=range(3),yticks=range(3),xticklabels=labs,yticklabels=labs,xlabel="Second reader")
    if k==0:a.set_ylabel("First reader")
    a.set_title("Third reader at "+labs[k],fontsize=12,weight="bold")
fig.suptitle("Three minus signs at the 27 reference settings",fontsize=14,weight="bold")
fig.savefig(ROOT/"threeregions.png",dpi=180)
