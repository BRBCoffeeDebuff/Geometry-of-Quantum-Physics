import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,blue,orange,gray
style(plt)
D = read("sixdelays-data")
curve = read("sixdelays-curve")
x = np.array([float(a["cycles"]) for a in curve])
y = np.array([float(a["bound"]) for a in curve])
fig,ax=plt.subplots(1,2,figsize=(10,4.3),layout="constrained")
ax[0].plot(x,x,lw=1.5,color=gray,ls="--",label="Frequency cost")
ax[0].plot(x,y,lw=2,color=blue,label="Lower bound")
ax[0].scatter(np.arange(6)/6,np.arange(6)/6,s=32,c=orange,zorder=4)
ax[0].set(title="Six points of contact",xlabel="Cycles per delay step",ylabel="Cycles per step",xlim=(-.02,1.02))
ax[0].legend(loc="upper left",frameon=False,fontsize=10)
for r,c,off,label in [(D[0],blue,-.17,"Capped  ·  mean 5/12"),(D[-1],orange,.17,"Uncapped example  ·  mean 1/4")]:
    ax[1].bar(np.arange(6)+off,[float(r["p"+str(k)]) for k in range(6)],width=.32,color=c,label=label)
ax[1].set(xticks=np.arange(6),xticklabels=["0","1/6","2/6","3/6","4/6","5/6"],xlabel="Cycles per delay step",ylabel="Fraction of incident action",title="Same six pairs, different clocks",ylim=(0,.68))
ax[1].legend(frameon=False,fontsize=10)
fig.savefig(ROOT/"sixdelays.png",dpi=170)
