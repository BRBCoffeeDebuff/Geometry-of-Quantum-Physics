"""Where the four shadows meet the classical limit."""
import numpy as np
from matplotlib import pyplot as plt
from matplotlib.ticker import PercentFormatter
from join import ROOT
from four import S,THETA,score,response,IDEAL,EPS,ANGLE,bound
ink,green,blue,orange,gray="#18374c","#007464","#385b95","#ba4b21","#536a7b"
plt.rcParams.update({"font.size":10.6,"axes.spines.top":False,"axes.spines.right":False,
 "text.color":ink,"xtick.color":ink,"ytick.color":ink,"axes.labelcolor":ink,"axes.edgecolor":ink})
fig=plt.figure(figsize=(15.5,6.7))
fig.text(.038,.918,"Four shadows of the same arrow",fontsize=21,weight="bold")
fig.text(.038,.834,"Choose one axis per launch. For any arrow, the two shorter projections sum to 41.42% of the sum of the two longer ones.",fontsize=12,color=gray)
gs=fig.add_gridspec(1,3,left=.04,right=.968,wspace=.37,width_ratios=[.99,1.,1.14],top=.68,bottom=.26)
a,b,c=[fig.add_subplot(gs[i]) for i in range(3)]
a.set_title("An arrow on the limit",loc="left",weight="bold",pad=14)
b.set_title("Two slopes balance the scores",loc="left",weight="bold",pad=14,fontsize=11.7)
c.set_title("A margin at 95% survival",loc="left",weight="bold",pad=14)
theta=np.pi/8
z=2*np.array([np.cos(theta),np.sin(theta)])
px=2*np.cos(THETA-theta)
for j,t in enumerate(THETA):
    u=np.array([np.cos(t),np.sin(t)])
    a.plot(*np.array([-2.27*u,2.27*u]).T,color="#ccdae2",lw=1.15)
    end=u*px[j]
    color=orange if j>=2 else green
    a.plot(*np.array([end,z]).T,ls="--",color=gray,lw=1.)
    a.plot([0,end[0]],[0,end[1]],color=color,lw=3.7,zorder=3)
    a.scatter(*end,color=color,s=28,zorder=4)
a.annotate("",xy=z,xytext=(0,0),arrowprops=dict(arrowstyle="-|>",color=ink,lw=2.3,shrinkA=0,shrinkB=0))
a.text(1.93,.85,"Arrow",color=ink,fontsize=10)
a.scatter([0],[0],s=28,color=ink,zorder=5)
for x,y,t,col in [(1.41,1.33,'1.848',green),(1.83,-.34,'1.848',green),(-.69,.78,'0.765',orange),(.67,-.9,'0.765',orange)]:
    a.text(x,y,t,color=col,fontsize=10.5,weight="bold")
a.set(xlim=(-2.07,2.77),ylim=(-2.03,2.03))
a.set_aspect("equal")
a.axis("off")
x=np.unique(np.r_[np.linspace(0,3.8,501),1.,2+np.sqrt(2)])
b.plot(x,score(S*x),color=ink,lw=2.4)
for t,col,label in [(px[2],orange,"Short pair"),(px[0],green,"Long pair")]:
    v=score(S*t)
    b.vlines(t,0.,v,color=col,ls="--",lw=1.3)
    b.scatter([t],[v],s=64,color=col,zorder=5)
    b.text(t+.13,v+.09 if col==green else v-.14,label,color=col,weight="bold",fontsize=10)
b.set(xlabel="Absolute reading / peak position",ylabel="Score",xticks=[0,1,2,3],ylim=(0,1.12),xlim=(-.025,3.8))
eff=np.linspace(.72,1.,401)
c.plot(eff,response(eff),color=blue,lw=2.8)
c.axhline(IDEAL,color=green,ls="--",lw=1.8)
ceiling=bound(EPS,ANGLE)[1]
c.axhline(ceiling,color=orange,ls="--",lw=1.8)
c.text(.79,.697,"Exact ceiling 0.7071",color=green,fontsize=10)
c.text(.718,.7235,"Error bound 0.7186",color=orange,fontsize=10)
c.scatter([.95],[response(.95)],color=blue,s=47,zorder=3)
c.annotate("Quantum 0.7500",xy=(.95,response(.95)),xytext=(.73,.756),
           arrowprops=dict(arrowstyle="->",color=gray),color=blue,fontsize=10.8)
c.set(xlabel="Survival of the excitation",ylabel="Mean score on tagged trials",xticks=[.75,.8,.85,.9,.95,1.0],xlim=(.712,1.002),ylim=(.68,.77))
c.xaxis.set_major_formatter(PercentFormatter(1,0))
for ax in [b,c]:
    ax.grid(axis="y",lw=.7,color="#d4e0e6")
    ax.set_axisbelow(True)
fig.text(.038,.076,"Lengths at left use the score peak as one unit. The orange line at right allows for angle and reading errors. Separate allowances cover invalid trials and sampling.",fontsize=10.7,color=gray)
fig.savefig(ROOT/"four.png",dpi=160)
