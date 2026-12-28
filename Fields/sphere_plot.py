"""A finite sphere rule and its worst spin response."""
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np
from regions import ROOT

ink,green,blue,orange,gray="#18374c","#007464","#385b95","#ba4b21","#536a7b"
plt.rcParams.update({"font.size":10.4,"axes.spines.top":False,"axes.spines.right":False,
    "text.color":ink,"xtick.color":ink,"ytick.color":ink,"axes.labelcolor":ink,"axes.edgecolor":ink})
fig=plt.figure(figsize=(15.,6.28))
grid=fig.add_gridspec(1,3,width_ratios=[1.,1.24,.84],left=.05,right=.97,bottom=.24,top=.70,wspace=.385)
a=fig.add_subplot(grid[0],projection='mollweide')
b=fig.add_subplot(grid[1])
c=fig.add_subplot(grid[2])
fig.text(.04,.902,"Check both ends of an axis",size=21,weight="bold")
fig.text(.04,.829,"The original directions all favored north. Balanced tests across the sphere catch a receiver that always returns north.",size=12.1,color=gray)
axes=np.genfromtxt(ROOT/"sphere-axes.csv",delimiter=",",names=True)
for sign,color in [(1,green),(-1,blue)]:
    lon=np.arctan2(sign*axes["y"],sign*axes["x"])
    lon=(lon+np.pi/18+np.pi)%(2*np.pi)-np.pi
    lat=np.arcsin(sign*axes["z"])
    a.scatter(lon,lat,s=1650*axes["weight"],color=color)
a.set_xticklabels([])
a.set_yticklabels([])
a.grid(color="#ced9e1",lw=.5,zorder=-2)
a.set_axisbelow(True)
a.set_title("81 axes, 162 directions",loc="left",pad=42,weight="bold")
a.text(.5,-.24,"Larger dots are sampled more often.",ha="center",transform=a.transAxes,color=gray,size=10.4)
b.set_title("Hardest case in each spin sector",loc="left",pad=16,weight="bold")
data=np.genfromtxt(ROOT/"sphere-gaps.csv",delimiter=",",names=True,dtype=None,encoding="utf-8")
for key,col,title in [('cartesian',gray,'3 axes'),('ico',orange,'6 axes'),('grid81',green,'81 axes')]:
    d=data[(data['rule']==key)&(data['n']>1)&(data['n']<=31)]
    b.plot(d["n"],d['gap'],color=col,lw=2.2,marker="o",ms=4,label=title)
b.axhline(1/6,color=ink,ls="--",lw=1.2)
b.text(30.8,.171,"1/6",color=ink,ha="right",size=10,weight="bold")
b.legend(loc="upper center",frameon=False,ncol=3,handlelength=1.2,columnspacing=1.,fontsize=9.4)
b.set(ylim=(0,.31),xlim=(2,32),xticks=[3,9,15,23,31],ylabel="Minimum matched failure",xlabel="Twice the total spin")
b.yaxis.set_major_formatter(PercentFormatter(1,0))
c.set_title("Input ignored, 85 spins",loc="left",weight="bold",pad=16)
tail=np.genfromtxt(ROOT/"majority-size.csv",delimiter=",",names=True)
y=[tail["mean_failure"][tail["n"]==85][0],.5]
c.bar([0,1],y,color=[orange,green],width=.58)
c.set(yscale="log",ylim=(1e-8,4),yticks=[1e-8,1e-6,1e-4,1e-2,1],
      xticks=[0,1],xticklabels=["Original\nfour marks","Balanced\naxes"],ylabel="Failure probability (log scale)")
c.text(0,2e-6,"0.81 per million",ha="center",weight="bold",color=orange,size=9.7)
c.text(1,1.06,"50%",ha="center",weight="bold",color=green)
for p in [b,c]:
    p.grid(axis='y',color="#ced9e1",lw=.65)
    p.set_axisbelow(True)
fig.text(.04,.094,"Middle panel shows selected sectors. The proof guarantees at least one failure in six on average outside the ideal sector, at every size.",size=10.9)
fig.text(.04,.046,"The bound assumes a calibrated singlet source, a fixed quantum channel and a common rotation followed by a majority vote.",size=10.6,color=gray)
fig.savefig(ROOT/"sphere.png",dpi=165)
