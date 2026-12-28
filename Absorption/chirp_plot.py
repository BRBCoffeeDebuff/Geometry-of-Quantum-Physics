"""The mirrored alternatives and what changes under a wrong calibration."""
from common import ROOT,read,style,ink,blue,green,orange,gray
import matplotlib.pyplot as plt
import numpy as np

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,4.55))
y=np.linspace(-.45,.45,301)
a.plot(y,y*y,color=gray,lw=2)
a.plot([-.25,.25],[.25**2]*2,color=green,ls="--",lw=2)
a.scatter([-.25,.25],[.25**2]*2,color=green,s=50,zorder=4)
a.annotate("Clock 0.625",(-.25,.25**2),(-.25,.133),ha="center",
           arrowprops=dict(arrowstyle="->",color=gray))
a.annotate("Clock 0.125",(.25,.25**2),(.25,.133),ha="center",
           arrowprops=dict(arrowstyle="->",color=gray))
a.text(0,.075,"Same phase shift",ha="center",color=green)
a.set(ylim=(-.009,.218),xticks=[-.4,-.25,0,.25,.4],yticks=[0,.0625,.125,.1875],
      yticklabels=["0","1/16","1/8","3/16"],ylabel=r"Quadratic factor $y^2$",
      xlabel="Energy offset from the carrier")
a.set_title("Two ways to make total energy 6.375",loc="left",pad=13,fontweight="bold")
g=read("chirp-control")
h=read("chirp-data")
labels=["0","1","16","128","249"]
for col,key,title,off in [(blue,"correct","Correct",-.18),(orange,"wrong","Wrong",.18)]:
    v=[float(next(t[key] for t in g if t["reader"]=="known_zero" and t["n"]=="256"
                        and t["beta"]==z)) for z in labels]
    b.bar(np.arange(len(labels))+off,v,.34,color=col,label=title)
b.axhline(float(h[0]["correct"]),color=green,ls="--",lw=2,label="Paired reader, correct")
b.set(xticks=np.arange(len(labels)),xticklabels=labels,ylim=(0,.77),xlabel=r"Dispersion coefficient $\beta$",
      ylabel="Fraction per launch")
b.set_title("A three-level reader calibrated at zero",loc="left",fontweight="bold",pad=13)
b.legend(frameon=False,loc="upper right",fontsize=10)
fig.subplots_adjust(wspace=.29,left=.07,bottom=.17,top=.85,right=.98)
fig.savefig(ROOT/"chirp.png",dpi=180)
