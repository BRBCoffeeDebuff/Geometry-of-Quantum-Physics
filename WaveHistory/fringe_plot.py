"""Binary comparison, refinement, and dependence on readout losses in 27S."""
import numpy as np
from matplotlib import pyplot as plt
from matplotlib.ticker import PercentFormatter
from join import ROOT
from fringe import A, SIGMA, EDGE, summaries
ink,green,blue,orange,gray="#16394e","#007464","#365c96","#b54119","#536a7b"
plt.rcParams.update({"font.size":10.7,"axes.spines.top":False,"axes.spines.right":False,
 "text.color":ink,"xtick.color":ink,"ytick.color":ink,"axes.labelcolor":ink,"axes.edgecolor":ink})
fig=plt.figure(figsize=(15.8,6.35))
fig.text(.045,.92,"What gets lost in a yes-or-no question?",fontsize=21,weight="bold")
fig.text(.045,.842,"A deliberately narrow meter passes every separate binary comparison. Three bins together put a lower ceiling on interference.",fontsize=12.2,color=gray)
gs=fig.add_gridspec(1,3,left=.062,right=.97,wspace=.38,width_ratios=[1.,1.08,1.],top=.683,bottom=.258)
a,b,c=[fig.add_subplot(gs[i]) for i in range(3)]
a.set_title("1   Sort each path into bins",loc="left",weight="bold",pad=14)
b.set_title("2   Compare the ceilings",loc="left",weight="bold",pad=14)
c.set_title("3   Keep the missed readings",loc="left",weight="bold",pad=14)
x=np.linspace(-3,3,601)
a.axvspan(-EDGE,EDGE,color="#e4eaef")
for bias,color,label in [(-A,blue,"Left"),(A,green,"Right")]:
    a.plot(x,np.exp(-.5*((x-bias)/SIGMA)**2)/(SIGMA*np.sqrt(2*np.pi)),color=color,lw=2.4)
    a.text(2.83*bias,.36,label,color=color,weight="bold",ha="center")
a.text(0,.536,"Middle",color=gray,ha="center",fontsize=9.4)
a.set(xlim=(-3,3),ylim=(0,.58),xlabel="Meter reading",ylabel="Probability density")
b.set(ylim=(.765,.886),xlim=(-.42,2.42),ylabel="Maximum interference contrast")
v=summaries(A,SIGMA,0.)
for i,key in enumerate(["unflagged_sign_bound","three","full"]):
    height=v[key]
    color=green if i==0 else orange
    b.vlines(i,.765,height,color=color,lw=6,alpha=.65)
    b.plot(i,height,"o",ms=9,color=color)
    b.text(i,height+.0075,f"{height:.4f}",color=color,ha="center",weight="bold")
b.set_xticks([0,1,2],["Best binary","Three bins","Full value"])
b.axhline(v['input'],ls="--",lw=1.6,color=ink)
b.text(2.36,v["input"]+.006,"Required 0.8549",ha="right",weight="bold",fontsize=9.7)
b.set_yticks([.78,.8,.82,.84,.86,.88])
e=np.linspace(0,.30,101)
c.plot(e,v["input"]-v["tangent"]-(1-v["tangent"])*e,color=blue,lw=2.4)
r=np.genfromtxt(ROOT/"fringe-power.csv",delimiter=",",names=True)
c.scatter(r["erase"],r["gap"],color=blue,s=40)
c.axhline(0,color=ink,lw=1.)
c.axhline(r["threshold"][0],lw=1.5,ls="--",color=orange)
c.text(.297,.016,"Test threshold",ha="right",color=orange,weight="bold",fontsize=9.8)
c.text(.043,.031,"Planned 2%",color=blue,weight="bold",fontsize=9.8)
c.set(xlim=(-.01,.302),ylim=(-.022,.04),xlabel="Meter readings missed",ylabel="Contrast minus fixed score",
      xticks=[0,.1,.2,.3])
c.xaxis.set_major_formatter(PercentFormatter(1,0))
for ax in [a,b,c]:
    ax.grid(axis="y",lw=.7,color="#d4e0e6")
    ax.set_axisbelow(True)
fig.text(.052,.084,"Middle panel assumes no misses. The right panel uses a conservative linear score, 200,000 trials per axis and complete reference signs. All values are predictions.",fontsize=10.4,color=gray)
fig.savefig(ROOT/"fringe.png",dpi=160)
