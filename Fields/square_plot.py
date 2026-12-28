"""A rigid square, worst response over degrees, and a calibrated failure."""
import csv
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np
from square import TSTAR, shape, eigenvalue
from regions import ROOT

ink,green,blue,orange,gray="#18374c","#007464","#385b95","#ba4b21","#536a7b"
plt.rcParams.update({"font.size":10.4,"axes.spines.top":False,"axes.spines.right":False,
    "text.color":ink,"xtick.color":ink,"ytick.color":ink,"axes.labelcolor":ink,"axes.edgecolor":ink})
fig,(ax,bx,cx)=plt.subplots(1,3,figsize=(15.,6.3),gridspec_kw={"width_ratios":[.86,1.35,.86]})
fig.subplots_adjust(left=.045,right=.97,bottom=.255,top=.707,wspace=.36)
fig.text(.04,.897,"One square can test the mixture rule",size=21,weight="bold")
fig.text(.041,.827,"Choose one end of a diagonal at random. Compare the two diagonals. Rotate the whole square and repeat.",size=12.4,color=gray)
ax.set_title("Four preparations",loc="left",weight="bold",pad=14)
P=np.array([[0.,.82,-np.sqrt(1-.82**2)],[0.,np.sqrt(1-.82**2),.82]])
P[1,1:]*=.57
P[1,0]=np.sqrt(1-.57**2)
angle=np.linspace(0,2*np.pi,361)
ax.plot(np.cos(angle),np.sin(angle),color="#bbcbd5")
for z in [0.,np.sqrt(TSTAR)]:
    r=np.sqrt(1-z*z)
    ax.plot(*(P@np.array([np.full(len(angle),z),r*np.cos(angle),r*np.sin(angle)])),color="#afc1ce",lw=1,ls=":")
p=P@shape(TSTAR).T
ax.plot(*p[:,[0,2,1,3,0]],lw=1.2,color="#9eacba")
for sl,col in ((slice(2),blue),(slice(2,4),orange)):
    ax.plot(*p[:,sl],color=col,lw=2.8,marker="o",ms=8)
mid=p.mean(1)
ax.plot([0.,0.],[0.,mid[1]],lw=2,color=ink,ls="--")
ax.scatter([0.,0.],[0.,mid[1]],color=ink,edgecolor="white",zorder=8,s=60)
ax.text(.08,-.20,"Sphere center",size=9.7)
ax.annotate("Shared midpoint",xy=mid,xytext=(-.75,-.61),color=ink,size=10.3,weight="bold",
            arrowprops=dict(arrowstyle="->",color=ink,connectionstyle="arc3,rad=-.32"))
ax.set(xlim=(-1.07,1.07),ylim=(-1.08,1.12),aspect="equal")
ax.axis("off")
bx.set_title("Sensitivity to the hardest pattern",weight="bold",loc="left",pad=15)
scan=np.genfromtxt(ROOT/"square-scan.csv",delimiter=",",names=True)
t=scan['t']
bx.fill_between(t,0,scan["worst_through_60"],color="#d6eee9")
bx.plot(t,scan["worst_through_60"],lw=2.1,color=green)
for u,txt,where in [(TSTAR,"Best  0.23584",(.375,.327)),(1/7,"1/7",(.044,.062)),(1/3,"1/3",(.39,.04))]:
    v=eigenvalue(4,TSTAR) if u==TSTAR else 0.
    cc=green if u==TSTAR else orange
    bx.scatter(u,v,color=cc,zorder=4,s=43)
    bx.annotate(txt,xy=(u,v),xytext=where,arrowprops=dict(arrowstyle="->",color=cc),color=cc,weight="bold")
bx.set(xlim=(0,1),ylim=(-.012,.37),xlabel="Squared height of the square",ylabel="Mean square signal / residual variance",yticks=[0,.1,.2,.3])
cx.set_title("A hidden pattern",loc="left",weight="bold",pad=15)
with (ROOT/"square-counts.csv").open() as fp:
    counts=list(csv.DictReader(fp))[::-1]
for i,col in [(1,blue),(2,orange)]:
    y=[float(r["mean"+str(i)]) for r in counts]
    x=np.array([0.,1.])+(i-1.5)*.34
    cx.bar(x,y,color=col,width=.30,label="Diagonal "+str(i))
    for a,b in zip(x,y):
        cx.text(a,b+.015,f"{b:.1%}",ha="center",size=10,color=col,weight="bold")
cx.set(ylim=(0,.84),xticks=[0,1],xticklabels=["Blind height\nsquared = 1/3","Best height\nsquared ≈ 0.236"],ylabel="Probability of A")
cx.legend(fontsize=9,loc="upper center",ncol=2,frameon=False,columnspacing=.9,handlelength=1.2)
cx.yaxis.set_major_formatter(PercentFormatter(1,0))
for p in [bx,cx]:
    p.set_axisbelow(True)
    p.grid(axis="y",lw=.6,color="#d1dce2")
fig.text(.041,.093,"Middle panel scans degrees 2 to 60. An exact calculation also bounds every higher degree at the optimum.",size=11.2)
fig.text(.041,.048,"Right panel shows a deliberately nonlinear fifth-degree response. Quantum measurements predict equal rates for both diagonals at either height.",size=10.6,color=gray)
fig.savefig(ROOT/"square.png",dpi=165)
