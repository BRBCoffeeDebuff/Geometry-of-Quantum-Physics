"""Two continuous guides, a withheld combination and the two product intervals."""
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np
from join import ROOT

def table(name):
    return np.genfromtxt(ROOT/("join-"+name+".csv"),delimiter=",",names=True,encoding="utf8",dtype=None)

ink,green,blue,orange,gray="#18374c","#007464","#385b95","#ba4b21","#536a7b"
plt.rcParams.update({"font.size":10.6,"axes.spines.top":False,"axes.spines.right":False,
    "text.color":ink,"xtick.color":ink,"ytick.color":ink,"axes.labelcolor":ink,"axes.edgecolor":ink})
fig=plt.figure(figsize=(14.6,7.65))
fig.text(.036,.918,"One more combination exposes the missing wave",size=21,weight="bold")
fig.text(.036,.855,"Two sections exchange light between guides. Only the power leaving the upper guide is used in the test.",size=12.1,color=gray)
a=fig.add_axes([.041,.53,.918,.25])
a.set_xlim(-.20,2.40)
a.set_ylim(-.36,1.35)
a.axis("off")
x=np.linspace(0,2,600)
y=.47-.32*np.sin(np.pi*x)**4
for sign,color in [(1,green),(-1,blue)]:
    a.plot(x,.5+sign*y,lw=5,color=color,solid_capstyle="round")
for i,label in enumerate(["First section","Second section"]):
    a.text(.5+i,1.19,label,ha="center",weight="bold",fontsize=12)
a.text(-.034,.97,"Light in",ha="right",va="center",weight="bold",color=green)
a.text(-.034,.03,"Empty",ha="right",va="center",color=gray)
a.text(2.04,.97,"Read power",va="center",weight="bold",color=green)
a.text(2.04,.03,"Other output",va="center",color=blue)
a.axvline(1,.15,.86,ls=":",color=gray,lw=1.4)
a.text(1,-.26,"The second guide carries phase across this join.",ha="center",color=blue)
b=fig.add_axes([.076,.172,.415,.27])
d=table("fit")
v=np.arange(4)
b.bar(v,d["power"],color=green,width=.53,label="Two coherent guides")
b.scatter(v,d["predicted"],s=84,marker="_",linewidth=3,color=orange,zorder=3,label="One-mode fit")
b.set(xticks=v,xticklabels=["1 + 1","1 + 2","2 + 1","2 + 2"],ylim=(0,.61),ylabel="Power fraction",xlim=(-.57,3.75))
b.yaxis.set_major_formatter(PercentFormatter(1,0))
b.set_title("Fit three pairs, predict the fourth",loc="left",size=12.3,weight="bold",pad=12)
b.legend(frameon=False,loc="upper right",fontsize=9.7)
b.text(3,.195,"7.95% fitted",ha="center",color=orange,weight="bold",size=10)
b.text(3,.125,"4.82% wave",ha="center",color=green,weight="bold",size=10)
b.grid(axis="y",color="#d4e0e6",lw=.8)
b.set_axisbelow(True)
c=fig.add_axes([.592,.172,.365,.27])
c.set_title("The two products must agree",loc="left",size=12.3,weight="bold",pad=12)
r=table("test")[2]
for i,k,color,label in [(0,"cross",blue,"Off-diagonal"),(1,"diagonal",green,"Diagonal")]:
    l,h=r[k+"_low"],r[k+"_high"]
    c.plot([l,h],[i,i],lw=6,solid_capstyle="round",color=color)
    c.text((l+h)/2,i+.21,f"{l:.3f} to {h:.3f}",color=color,weight="bold",ha="center",size=10)
    c.text(.174,i-.02,label,ha="right",va="center",size=10)
c.set(yticks=[],xlim=(.17,.415),ylim=(-.45,1.62),xticks=[.2,.25,.3,.35,.4])
c.spines["left"].set_visible(False)
c.grid(axis="x",color="#d4e0e6",lw=.8)
c.set_axisbelow(True)
fig.text(.035,.065,"Simulated counts give disjoint 99% simultaneous intervals. The single-amplitude minimum fails even though every pair works on its own.",size=11.1)
fig.text(.035,.025,"Both classical waves and single-excitation quantum mechanics predict this result. The test does not exclude a cost that keeps both guides.",size=10.6,color=gray)
fig.savefig(ROOT/"join.png",dpi=165,facecolor="white")
