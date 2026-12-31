"""27V. Geometric retiming, inertial energy and fixed/transported readout."""
import numpy as np
from matplotlib import pyplot as plt
from matplotlib.ticker import PercentFormatter
from window import moved,predict,AMP
from join import ROOT
ink,green,blue,orange,gray="#16394e","#007464","#365c96","#b54119","#536a7b"
plt.rcParams.update({"font.size":10.5,"axes.spines.top":False,"axes.spines.right":False,
 "text.color":ink,"xtick.color":ink,"ytick.color":ink,"axes.labelcolor":ink,"axes.edgecolor":ink})
fig=plt.figure(figsize=(15.8,6.6))
fig.text(.048,.916,"The same message can fit into a later, narrower pulse",fontsize=21,weight="bold")
fig.text(.048,.842,"Keep the observation window fixed. Move the pulse and its receiver together, then try moving just the pulse.",fontsize=12.4,color=gray)
gs=fig.add_gridspec(1,3,left=.058,right=.97,wspace=.37,width_ratios=[1.07,1.,1.09],top=.671,bottom=.26)
a,b,c=[fig.add_subplot(gs[i]) for i in range(3)]
a.set_title("1   Move the signal",loc="left",weight="bold",pad=15)
b.set_title("2   Count the energy cost",loc="left",weight="bold",pad=15)
c.set_title("3   Try to read the bit",loc="left",weight="bold",pad=15)
x=np.linspace(-1,1,2049)
a.axvspan(.25,.75,color="#e9eff2")
for r,col in [(0,blue),(1.25,orange)]:
    a.plot((x+1)/2,moved(x,r)[0]*AMP,color=col,lw=2.7)
a.set(xlim=(0,1),ylim=(0,.99),xticks=[0,.25,.5,.75,1],xlabel="Fraction of the time window",ylabel="Displacement profile")
a.text(.5,.85,"Initial",ha="center",weight="bold",color=blue)
a.text(.91,.85,"Later",ha="center",weight="bold",color=orange)
a.text(.5,.105,"Fixed receiver",ha="center",color=gray,fontsize=9.8)
data=np.genfromtxt(ROOT/"window-pulses.csv",names=True,delimiter=",")
data=data[data["factor"]==1]
r=np.linspace(-1.5,1.5,201)
b.plot(r,[predict(t)/predict(0.) for t in r],lw=2.6,color=blue)
b.scatter([0,1.25],[1,predict(1.25)/predict(0)],s=54,color=[blue,orange],zorder=3)
b.text(0,1.53,"Minimum",ha="center",color=blue,weight="bold")
b.text(.98,3.95,"3.86×",ha="right",color=orange,weight="bold")
b.set(xlim=(-1.55,1.55),ylim=(0,6.5),xticks=[-1.5,-.75,0,.75,1.5],xlabel="Timing parameter r",ylabel="Energy relative to initial pulse")
c.axhline(.5,color=gray,ls="--",lw=1.1)
c.text(.08,.53,"Chance",color=gray,fontsize=9.4)
c.plot(data["r"],data["fixed"],"o-",lw=2.2,ms=5.2,color=orange)
c.plot(data["r"],data["matched"],"o-",lw=2.2,ms=5.2,color=green)
c.text(.91,.727,"Fixed",color=orange,weight="bold")
c.text(.65,.16,"Adjusted",color=green,weight="bold")
c.set(xlim=(-.045,1.544),ylim=(0,.86),xticks=[0,.25,.5,.75,1,1.25,1.5],
      xlabel="Timing parameter r",ylabel="Probability of wrong sign")
c.yaxis.set_major_formatter(PercentFormatter(1,0))
for ax in (a,b,c):
    ax.grid(axis="y",lw=.7,color="#d4e0e6")
    ax.set_axisbelow(True)
fig.text(.052,.079,"Ideal one-way quantum field. The right panel uses a fixed sign convention, so an inverted response can be worse than chance. The plotted lines connect tested settings.",fontsize=10.35,color=gray)
fig.savefig(ROOT/"window.png",dpi=160)
