"""How a bounded function of one random projection detects a nonclassical state."""
import numpy as np
from matplotlib import pyplot as plt
from join import ROOT
from shadow import design, density, inside, score
ink,green,blue,orange,gray="#18374c","#007464","#385b95","#ba4b21","#536a7b"
plt.rcParams.update({"font.size":10.6,"axes.spines.top":False,"axes.spines.right":False,
 "text.color":ink,"xtick.color":ink,"ytick.color":ink,"axes.labelcolor":ink,"axes.edgecolor":ink})
fig=plt.figure(figsize=(15.1,6.6))
fig.text(.038,.917,"One shadow can test the whole plane",fontsize=21,weight="bold")
fig.text(.038,.835,"Choose a fresh angle after preparing the vibration. Measure only how far it projects onto that direction.",fontsize=12,color=gray)
gs=fig.add_gridspec(1,3,left=.038,right=.966,wspace=.36,width_ratios=[.83,1.2,1.05],top=.691,bottom=.255)
a,b,c=[fig.add_subplot(gs[i]) for i in range(3)]
a.set_title("A hidden arrow",loc="left",weight="bold",pad=14)
b.set_title("Closest classical prediction",loc="left",weight="bold",pad=14)
c.set_title("A score for one reading",loc="left",weight="bold",pad=14)
eta=.95
lo,hi,cap,tv=design(eta)
s=np.linspace(0,2*np.pi,401)
a.plot(np.cos(s),np.sin(s),color="#bacad5",lw=1.4)
a.plot([-1.24,1.24],[0,0],color=gray,lw=1.2)
theta=.88
px,py=np.cos(theta),np.sin(theta)
a.plot([px,px],[py,0],color=gray,lw=1.,ls="--")
for x,y,col in [(px,py,green),(px,0,orange)]:
    a.annotate("",xy=(x,y),xytext=(0,0),arrowprops=dict(arrowstyle="-|>",color=col,lw=3.1,shrinkA=0,shrinkB=0))
a.scatter([0],[0],s=24,color=ink,zorder=5)
a.text(.3,-.18,"Reading",color=orange,ha="center")
a.text(-.52,.60,"Vibration",color=green,ha="center")
a.annotate("",xy=(.28,.38),xytext=(-.27,.59),arrowprops=dict(arrowstyle="->",color=green))
a.text(0,-1.29,"A new direction each time",ha="center",color=gray,fontsize=10)
a.set_aspect("equal")
a.axis("off")
x=np.unique(np.r_[np.linspace(-3.8,3.8,1501),-lo,-hi,lo,hi])
f=density(x,eta)
q=f-inside(x,hi,eta)
b.fill_between(x,q,f,where=f>=q,color=blue,alpha=.15)
b.fill_between(x,q,f,where=f<q,color=orange,alpha=.15)
b.plot(x,f,lw=2.6,color=blue,label="Quantum, 95% survival")
b.plot(x,q,color=orange,ls="--",lw=2.3,label="Closest classical mixture")
b.set(ylabel="Probability density",xlabel="Signed projection",xticks=np.arange(-3,4),xlim=(-3.8,3.8),ylim=(-.004,.380))
b.legend(loc="upper center",frameon=False,fontsize=9.4)
u=np.r_[0.,lo,lo+1.e-8,np.linspace(lo+1.e-6,hi,141),np.linspace(hi,4,501)]
c.plot(u,score(u,lo,hi),lw=2.7,color=green)
c.axhline(cap,ls="--",color=orange,lw=1.8)
c.text(3.96,cap-.1,"Classical ceiling 0.707",ha="right",color=orange,fontsize=10)
c.scatter([lo,hi],[0.,1.],s=35,color=green,zorder=4)
c.scatter([lo],[1.],s=35,edgecolors=green,facecolors="white",zorder=4)
for xx,word in [(lo,"0.68"),(hi,"1.53")]:
    c.text(xx,1.055,word,ha="center",color=green)
c.set(ylabel="Score",xlabel="Absolute projection",xlim=(-.04,4.1),ylim=(-.04,1.16),yticks=[0,.25,.5,.75,1])
for ax in [b,c]:
    ax.grid(axis="y",lw=.7,color="#d4e0e6")
    ax.set_axisbelow(True)
fig.text(.038,.082,"The reading is in vacuum RMS units. The quantum mean score is 0.815. Every classical mixture averages at most 0.707. A distribution of arrows reaches that ceiling.",fontsize=10.6,color=gray)
fig.savefig(ROOT/"shadow.png",dpi=160)
