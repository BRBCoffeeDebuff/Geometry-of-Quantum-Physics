"""The exact theorem has two distinct boundaries: altered source and finite precision."""
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np
from regions import ROOT

ink,green,blue,orange,gray="#18374c","#007464","#385b95","#ba4b21","#536a7b"
plt.rcParams.update({"font.size":10.4,"axes.spines.top":False,"axes.spines.right":False,
    "text.color":ink,"xtick.color":ink,"ytick.color":ink,"axes.labelcolor":ink,"axes.edgecolor":ink})
fig,(a,b,c)=plt.subplots(1,3,figsize=(15.,6.3),gridspec_kw={"width_ratios":[1.,1.,1.]})
fig.subplots_adjust(left=.064,right=.97,bottom=.245,top=.70,wspace=.39)
fig.text(.04,.90,"What four perfect checks can miss",size=21,weight="bold")
fig.text(.041,.828,"Changing the source and relaxing perfect verification lead to different failures of a majority detector.",size=12.4,color=gray)
a.set_title("Five spins, equatorial tags",loc="left",weight="bold",pad=16)
data=np.genfromtxt(ROOT/"majority-five.csv",delimiter=",",names=True)
for field,color,name in [("equator",blue,"Equator"),("meridian",orange,"Meridian"),("single",gray,"One spin")]:
    a.plot(data["cosine"],data[field],label=name,lw=2.45 if field!="single" else 1.6,
           ls="-" if field!="single" else "--",color=color)
a.vlines(.5,27/56,351/448,color=ink,lw=1.1)
a.scatter([.5,.5],[27/56,351/448],color=[orange,blue],zorder=5,s=38)
a.legend(loc="upper left",fontsize=9.3,borderpad=0,frameon=False)
a.set(ylim=(-.02,1.02),xlim=(-1,1),xlabel="Cosine to the first tag",ylabel="Chance of A given the tag")
a.yaxis.set_major_formatter(PercentFormatter(1,0))
b.set_title("Two ways to turn by 60°",loc="left",weight="bold",pad=16)
b.bar([0,1],[351/448,27/56],color=[blue,orange],width=.65)
for j,y in enumerate((351/448,27/56)):
    b.text(j,y+.025,f"{y:.2%}",ha="center",weight="bold",color=[blue,orange][j])
b.set(xticks=[0,1],xticklabels=["Along equator","Toward pole"],ylim=(0,1),ylabel="Chance of A given the tag")
b.yaxis.set_major_formatter(PercentFormatter(1,0))
b.text(.5,.92,"Both pass every matched test",size=10,color=gray,ha="center")
c.set_title("Original tags, input ignored",loc="left",weight="bold",pad=16)
sz=np.genfromtxt(ROOT/"majority-size.csv",delimiter=",",names=True)
c.semilogy(sz["n"],sz["mean_failure"],lw=2.7,color=green)
c.axhline(1e-6,lw=1,color=gray,ls="--")
c.scatter([85],[sz["mean_failure"][42]],color=green,s=46,zorder=4)
c.annotate("85 spins\n0.81 per million",xy=(85,sz["mean_failure"][42]),xytext=(106,1.e-3),
           arrowprops=dict(arrowstyle="->",color=green),color=green,weight="bold")
c.set(xlim=(0,205),ylim=(1e-14,1.),xticks=[1,51,101,151,201],
      xlabel="Number of spins",ylabel="Matched error (log scale)")
for p in [a,b,c]:
    p.grid(color="#ced9e1",lw=.65,axis="y")
    p.set_axisbelow(True)
fig.text(.04,.09,"Left and middle use a maximally entangled pair. The two curves refer to the same receiver, the same tag and different analyzer directions.",size=10.8)
fig.text(.04,.043,"Right panel returns to the partially entangled source. All four tag directions lie in one hemisphere, so an input-independent device can nearly pass.",size=10.6,color=gray)
fig.savefig(ROOT/"majority.png",dpi=165)
