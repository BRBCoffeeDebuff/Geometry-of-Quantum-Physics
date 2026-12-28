"""Show the transition pairing hidden by identical population curves."""
from common import read,ROOT,style,blue,orange,gray,ink,green
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np
style(plt)
fig,(a,b,c)=plt.subplots(1,3,figsize=(13.3,4.7),gridspec_kw={"width_ratios":[.85,.85,1.55]})
fig.subplots_adjust(left=.07,right=.97,top=.71,bottom=.18,wspace=.45)
fig.text(.05,.905,"The same thermal spectrum can hide different energy transfers",weight="bold",size=17)
fig.text(.05,.818,"At every temperature the two maps give exactly the same up and down rates. A second copy can reveal the pairing.",color=gray)
for ax,cross in [(a,False),(b,True)]:
    ax.set(xlim=(-.3,1.3),ylim=(-.11,1.61))
    ax.spines["bottom"].set_visible(False)
    ax.set_xticks([0,1],["Low label","High label"])
    ax.tick_params(axis="x",length=0,pad=8)
    ax.set_yticks([0,.5,1,1.5])
    ax.set_title("Gaps of .5 and 1.5" if cross else "Two gaps of 1",size=12,pad=12)
    for i in (0,1):
        x=i*.5
        y=1+.5*((1-i) if cross else i)
        ax.plot([-.19,.19],[x,x],lw=3,color=ink)
        ax.plot([.81,1.19],[y,y],lw=3,color=ink)
        ax.annotate("",xy=(.97,y-.03),xytext=(.03,x+.03),
             arrowprops=dict(arrowstyle="-|>",lw=2,color=orange if cross else blue,mutation_scale=15))
a.set_ylabel("Mechanical energy")
r=read("mirror-data")
col=lambda k:np.asarray([float(u[k]) for u in r])
c.plot(col("beta"),col("dark_cross"),lw=2.4,color=orange,label="Crossed")
c.plot(col("beta"),col("dark_straight"),lw=2.4,color=blue,label="Straight")
c.scatter([np.log(4)],[.00915055334687],color=orange,zorder=3)
c.set(xlabel="Inverse temperature in chosen units",ylabel="Dark reports per attempt",xlim=(0,5),ylim=(-.00065,.014))
c.yaxis.set_major_formatter(PercentFormatter(1,1))
c.set_title("Interfere two ways to make the change",size=12,pad=12)
c.legend(frameon=False,loc="upper right")
fig.savefig(ROOT/"mirror.png",dpi=180)
