"""An explicit polygon with a dark-port surprise at half a turn."""
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
import numpy as np
from common import ROOT,read,style,ink,blue,orange,green,gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,4.9),gridspec_kw={"width_ratios":[.9,1.25]})
fig.subplots_adjust(left=.04,right=.963,bottom=.19,top=.745,wspace=.26)
fig.text(.043,.92,"Good agreement next door can hide a reversed fringe",fontsize=17,weight="bold")
fig.text(.043,.845,"Each dot is an auxiliary direction for an arrival time. Nearby directions almost coincide.",color=gray)
a.set_aspect("equal")
a.set_xlim(-1.41,1.45)
a.set_ylim(-1.21,1.24)
a.axis("off")
a.set_title("32 bins, one turn",weight="bold",fontsize=12,pad=9)
t=np.arange(32)*np.pi/16
x,y=np.cos(t),np.sin(t)
a.scatter(x,y,color=blue,s=19)
for k,col in [(16,orange),(0,ink),(1,green)]:
    a.annotate("",(x[k],y[k]),(0,0),arrowprops=dict(arrowstyle="-|>",color=col,lw=2.5))
    a.scatter(x[k],y[k],s=47,color=col,zorder=5)
    a.text(x[k]*1.21,y[k]*1.25,str(k),ha="center",va="center",color=col,weight="bold")
a.text(0,-.341,"0 to 16",color=orange,ha="center",weight="bold")
a.text(0,-.555,"100% wrong",color=orange,ha="center")
a.text(0,.57,"0 to 1",color=green,ha="center",weight="bold")
a.text(0,.355,"0.961% wrong",color=green,ha="center")
a.text(.5,-.134,"Equal lengths, different phases",ha="center",transform=a.transAxes,color=gray)
rows=read("overlap-distant")
b.plot([.96073598,16],[100,100],lw=1.8,ls="--",color=gray)
b.set_title("Worst mean error across half a turn",loc="left",weight="bold",pad=9,fontsize=12)
for n,col in [(32,green),(16,blue),(8,orange)]:
    flip=100*float(next(r for r in rows if int(r["n"])==n)["flip"])
    b.plot([0,flip],[0,100],color=col,lw=2.7,zorder=n)
    b.scatter([flip],[100],s=40,color=col,zorder=45)
    b.text(flip,104.5,str(n)+" bins",ha="center",color=col,weight="bold",fontsize=10)
b.set_ylim(0,115)
b.set_xlim(0,16)
b.set_xlabel("Allowed neighboring error (%)",labelpad=10)
b.set_ylabel("Opposite-bin error (%)")
b.grid(axis="y",alpha=.21)
b.spines["left"].set_visible(False)
b.tick_params(length=0,pad=6)
fig.savefig(ROOT/"overlap.png",dpi=180)
