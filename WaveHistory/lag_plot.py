"""Dimension of mean timing predictions and a blind spot for distributions."""
from join import ROOT
import numpy as np
from matplotlib import pyplot as plt
from matplotlib.ticker import PercentFormatter

ink,green,blue,orange,gray="#18374c","#007464","#385b95","#ba4b21","#536a7b"
plt.rcParams.update({"font.size":10.9,"axes.spines.top":False,"axes.spines.right":False,
    "text.color":ink,"xtick.color":ink,"ytick.color":ink,"axes.labelcolor":ink,"axes.edgecolor":ink})
def read(name):
    return np.genfromtxt(ROOT/("lag-"+name+".csv"),names=True,delimiter=",",encoding="utf8",dtype=None)
fig=plt.figure(figsize=(14.4,6.88))
fig.text(.04,.914,"How many clock readings describe a pulse?",fontsize=21,weight="bold")
fig.text(.04,.835,"Only nearby slots can meet before the last delay. Their phase relations matter for the mean. Other details can still change the distribution.",fontsize=11.9,color=gray)
gs=fig.add_gridspec(1,3,left=.05,right=.97,wspace=.39,width_ratios=[.96,1.,1.11],top=.69,bottom=.243)
a,b,c=[fig.add_subplot(gs[i]) for i in range(3)]
a.set_title("Which slots can meet?",loc="left",weight="bold",pad=18)
b.set_title("Minimum number of means",loc="left",weight="bold",pad=18)
c.set_title("An invisible change",loc="left",weight="bold",pad=18)
a.set(xlim=(-.6,3.6),ylim=(-1.35,2.95))
a.axis("off")
a.scatter(range(4),[0]*4,s=160,color=ink,zorder=4)
for j in range(4):
    a.text(j,-.38,str(j),ha="center")
for g in (1,2,3):
    for j in range(4-g):
        x=np.linspace(0,g,120)
        a.plot(j+x,2.35*g/3*np.sin(np.pi*x/g),
               color=[green,blue,gray][g-1],lw=2.15,ls="--" if g==3 else "-")
a.text(1.5,2.58,"Too far for this budget",ha="center",color=gray,size=10.3)
a.text(1.5,-.89,"Four input slots, three added steps",ha="center",size=10.1)
r=read("rank")
r=r[r["n"]==4]
d=np.arange(7)
b.plot(d,[1,4,10,16,22,22,22],color=green,lw=2.5)
b.scatter(r["d"][:5],r["rank"][:5],color=green,s=40,zorder=3)
b.scatter(3,16,color=orange,s=91,zorder=4)
b.text(3.34,15.1,"16",weight="bold",color=orange,size=12.5)
b.set(xlim=(-.28,6.2),ylim=(0,25),xlabel="Maximum total delay in slots",yticks=[0,4,10,16,22])
v=read("shapes")
for s,col,label in ((1,green,"Equal phase"),(-1,orange,"Opposite phase")):
    q=v[v["sign"]==s]
    c.bar(q["slot"]-.18*s,q["probability"],color=col,width=.32,label=label)
c.set(xlabel="Output slot",ylim=(0,.84),xticks=range(5))
c.yaxis.set_major_formatter(PercentFormatter(1,0))
c.legend(frameon=False,fontsize=9.7,loc="upper left")
for ax in (b,c):
    ax.grid(axis="y",color="#d4e0e6",lw=.8)
    ax.set_axisbelow(True)
fig.text(.04,.092,"Left and center use four input slots. The example on the right starts with two slots and equal amounts of each polarization.",size=11.1)
fig.text(.04,.039,"Both histograms have mean 2. The two preparations agree in mean through every allowed cascade, even with unlimited delay.",size=10.5,color=gray)
fig.savefig(ROOT/"lag.png",dpi=165,facecolor="white")
