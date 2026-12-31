"""Compare the two observed confusion tables when the true slot is zero."""
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.ticker import PercentFormatter
import numpy as np
from common import ROOT,style,blue,ink,gray,green,orange
from witness import single
style(plt)
n=8
p=np.roll(single(n,.01)[0]**2,3)
fig,(a,b)=plt.subplots(1,2,figsize=(10.9,5.4))
fig.subplots_adjust(left=.06,right=.87,top=.72,bottom=.18,wspace=.10)
fig.text(.045,.922,"Same light, same individual accuracy, different mistakes",fontsize=16,weight="bold")
fig.text(.045,.849,"Either observer is correct 25.69% of the time. Both devices return the same wave channel.",color=gray)
cmap=LinearSegmentedColormap.from_list("reports",["#f6f8fa","#63bfbc",green,ink],N=256)
for ax,name,T,subtitle in [(a,"Independent reports",np.outer(p,p),"15.26% agreement"),
                            (b,"A copied answer",np.diag(p),"100% agreement")]:
    pic=ax.imshow(T,cmap=cmap,vmin=0,vmax=.26,interpolation="nearest")
    ax.set_xticks(range(8),np.arange(-3,5))
    ax.set_yticks(range(8),np.arange(-3,5))
    ax.set_title(name,weight="bold",pad=13)
    ax.set_xlabel("Observer A’s error in slots")
    ax.set_ylabel("Observer B’s error in slots")
    ax.tick_params(length=0,pad=5)
    ax.text(.5,-.245,subtitle,weight="bold",transform=ax.transAxes,ha="center",color=green)
    ax.add_patch(plt.Rectangle((2.5,2.5),1,1,fill=False,edgecolor=orange,lw=2))
    for s in ax.spines.values():
        s.set_visible(False)
cax=fig.add_axes([.89,.18,.015,.54])
fig.colorbar(pic,cax=cax,format=PercentFormatter(1,0))
cax.set_title("Pair rate",fontsize=10,pad=10)
fig.text(.045,.018,"The orange square marks two correct reports. A shift of four slots wraps around the clock.",fontsize=10,color=gray)
fig.savefig(ROOT/"witness.png",dpi=180)
