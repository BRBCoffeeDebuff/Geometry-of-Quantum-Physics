"""Reference geometry and the cost of fitting a nonlinear event probability."""
from matplotlib import pyplot as plt
from matplotlib.ticker import PercentFormatter
from matplotlib.patches import Circle
import numpy as np
from join import ROOT
from reference import P
ink,green,blue,orange,gray="#16394e","#007464","#365c96","#b54119","#536a7b"
plt.rcParams.update({"font.size":10.7,"axes.spines.top":False,"axes.spines.right":False,
 "text.color":ink,"xtick.color":ink,"ytick.color":ink,"axes.labelcolor":ink,"axes.edgecolor":ink})
fig=plt.figure(figsize=(15.4,6.45))
fig.text(.047,.916,"Two groups can agree before we know their sizes",fontsize=21,weight="bold")
fig.text(.047,.837,"Both reference states have 70% path probability and 50% sum probability. A fourth-power detector rule would force a change in at least one station’s totals.",fontsize=11.4,color=gray)
gs=fig.add_gridspec(1,3,left=.052,right=.968,wspace=.405,width_ratios=[1.,1.18,1.05],top=.67,bottom=.272)
a,b,c=[fig.add_subplot(gs[i]) for i in range(3)]
a.set_title("1   Two reference states",loc="left",weight="bold",pad=16)
b.set_title("2   A free weight cannot fit both",loc="left",weight="bold",pad=16)
c.set_title("3   Missing sorting labels",loc="left",weight="bold",pad=16)
a.set_aspect('equal')
a.add_patch(Circle((0,0),1,facecolor="#eff4f7",ec=gray,lw=1.2))
z=2*P-1
y=np.sqrt(1-z*z)
a.axhline(0,color="#acc0cb")
a.axvline(0,color="#acc0cb")
a.plot([-y,y],[z,z],lw=2.4,color=green)
a.scatter([-y,y],[z,z],s=96,color=green,zorder=3)
a.text(0,z+.09,"Same path bias",color=green,ha="center",weight="bold",fontsize=10)
a.text(0,-.43,"Sum bias is zero\nfor both",ha="center",color=gray,fontsize=10.2)
a.set(xlim=(-1.13,1.13),ylim=(-1.09,1.09),xlabel="Third reference component",ylabel="Path bias",xticks=[-1,0,1],yticks=[-1,0,.4,1])
w=np.linspace(.45,.74,400)
b.plot(w,P-w,lw=2.35,color=orange)
b.plot(w,w-P**2,lw=2.35,color=blue)
b.scatter([.595],[.105],s=75,color=ink,zorder=3)
b.text(.495,.224,"Tag",color=orange,weight="bold")
b.text(.645,.217,"Wave",color=blue,weight="bold")
b.text(.595,.031,"At least 10.5%",weight="bold",ha="center",fontsize=10)
b.set(xlim=(.45,.74),ylim=(-.05,.263),xticks=[.49,.595,.7],yticks=[0,.1,.2],xlabel="Tag probability with the test meter",ylabel="Change in a local probability")
b.axhline(0,lw=1,color=gray)
m=np.linspace(0,.5,300)
c.plot(m,np.maximum(P*(1-m)-P**2,0)/2,color=green,lw=2.5)
d=np.genfromtxt(ROOT/"reference-gaps.csv",delimiter=",",names=True)
d=d[(d["p"]==P)&(d["power"]==2)]
c.scatter(d["missing_aux"],d["by_lp"],s=42,color=green,clip_on=False,zorder=3)
c.text(.295,.049,"No guaranteed\ngap from 30%",color=green,weight="bold",fontsize=10)
c.set(xlim=(-.007,.51),ylim=(-.007,.115),xticks=[0,.1,.2,.3,.4,.5],yticks=[0,.05,.1],xlabel="Fraction of sorting labels missing",ylabel="Smallest possible larger change")
for ax in [b,c]:
    ax.grid(axis="y",lw=.7,color="#d4e0e6")
    ax.set_axisbelow(True)
    ax.yaxis.set_major_formatter(PercentFormatter(1,0))
    ax.xaxis.set_major_formatter(PercentFormatter(1,1 if ax==b else 0))
fig.text(.052,.082,"The reference circle shows the two states before mixing. Right panel allows arbitrary unidentified subgroups. The points are independent optimization checks.",fontsize=10.4,color=gray)
fig.savefig(ROOT/"reference.png",dpi=160)
