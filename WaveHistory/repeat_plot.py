"""Show calibration, repeat score and a false explanation at large radius."""
import numpy as np
from matplotlib import pyplot as plt
from join import ROOT
from repeat import U, observed_calibration

ink,green,blue,orange,gray="#18374c","#007464","#385b95","#ba4b21","#536a7b"
plt.rcParams.update({"font.size":10.6,"axes.spines.top":False,"axes.spines.right":False,
 "text.color":ink,"xtick.color":ink,"ytick.color":ink,"axes.labelcolor":ink,"axes.edgecolor":ink})
def read(name):
    return np.genfromtxt(ROOT/("repeat-"+name+".csv"),names=True,delimiter=",",encoding="utf8",dtype=None)
fig=plt.figure(figsize=(14.8,6.6))
fig.text(.04,.918,"Could the meter itself remember the first answer?",fontsize=20.5,weight="bold")
fig.text(.04,.833,"Use a fresh second meter after an unpredictable rotation and a small random push. Count both reports on every launch.",fontsize=12,color=gray)
gs=fig.add_gridspec(1,3,left=.068,right=.965,wspace=.395,width_ratios=[1.13,1.15,1.04],top=.681,bottom=.244)
a,b,c=[fig.add_subplot(gs[i]) for i in range(3)]
a.set_title("Calibrate the second meter",loc="left",weight="bold",pad=16)
b.set_title("Two reports of one",loc="left",weight="bold",pad=16)
c.set_title("How to fool the test",loc="left",weight="bold",pad=16)
v=read("grid")
x=np.linspace(0.,3.,400)
a.plot(x,100*observed_calibration(x,U),color=blue,lw=2.)
a.scatter(v["radius"],100*v["rate"],color=blue,edgecolors="white",lw=.6,s=32,zorder=3)
a.axhline(45,color=green,lw=1.5,ls="--")
a.text(.05,46.5,"Required ceiling after errors",color=green,fontsize=9.6)
a.set(ylim=(0,52),xlabel="Size of a calibration push",ylabel="Chance of reporting one (%)")
r=read("test")
bars=b.bar(np.arange(4),100*r["joint"]/r["launches"],width=.61,color=[green,blue,orange,orange])
b.bar_label(bars,fmt="%.1f",padding=4,fontsize=10.)
b.set(ylim=(0.,43),ylabel="Percentage of all launches",xticks=range(4),xticklabels=["Quantum","Classical","Shared\nmemory","Large\nkick"])
b.tick_params(axis="x",labelsize=9.4)
u=np.linspace(0,2*np.pi,300)
for radius,col in [(3.,blue),(8.,orange)]:
    c.fill(radius*np.cos(u),radius*np.sin(u),color=col,alpha=.09 if radius==3 else 0)
    c.plot(radius*np.cos(u),radius*np.sin(u),lw=2.,color=col)
c.set_aspect('equal')
c.set(xlim=(-9.0,9.0),ylim=(-9.5,9.))
c.text(.0,0.,"Probe\nregion",va="center",ha="center",color=blue,fontsize=9.5)
c.scatter([8],[0],s=60,color=orange,zorder=4)
c.annotate("Hidden label",(7.95,.2),(.6,5.),ha="center",color=orange,fontsize=10.,
           arrowprops=dict(arrowstyle="->",color=orange,connectionstyle="arc3,rad=-.15"))
c.text(0,-10.0,"Oscillator coordinates",ha='center',fontsize=10.)
c.axis("off")
for ax in [a,b]:
    ax.grid(axis="y",lw=.7,color="#d4e0e6")
    ax.set_axisbelow(True)
fig.text(.04,.065,"Each point and each bar uses 20,000 simulated launches. Orange controls reproduce frequent repeats by violating a premise of the comparison.",fontsize=10.7,color=gray)
fig.savefig(ROOT/"repeat.png",dpi=160)
