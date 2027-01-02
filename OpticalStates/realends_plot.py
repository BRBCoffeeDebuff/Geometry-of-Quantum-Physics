"""49R. What goes wrong when a gap requests uncorrected endpoints?"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,style,blue,orange,gray
from realends import ROOTS,mesh,tensor,projected,wanted
style(plt)
g=np.deg2rad([6,30])
v,tags=mesh(g)
T=tensor(v,tags)
a=np.linspace(-18,18,601)
both=np.array([projected(ROOTS+np.deg2rad([5,5,h]),g,v,tags,T,wanted) for h in a])[:,:,-1]
fig,ax=plt.subplots(figsize=(9.7,4.1),layout="constrained")
ax.axvspan(-6,6,color=gray,alpha=.10)
ax.plot(a,1000*both[:,0],color=blue,lw=2.8,label="Restored endpoints")
ax.plot(a,1000*both[:,1],color=orange,lw=2,ls="--",label="Original auxiliary labels")
ax.set(xlabel="Third reader’s offset from 60° (degrees)",ylabel="Three minuses per 1,000 trials",xticks=range(-18,19,3))
ax.set_title("A gap can still use a corrected endpoint",fontsize=13,weight="bold")
ax.legend(loc="upper left",frameon=False)
fig.savefig(ROOT/"realends.png",dpi=180)
