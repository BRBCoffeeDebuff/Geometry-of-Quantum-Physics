"""27R. Same rounded law at two resolutions, plus the finite calibration loophole."""
from matplotlib import pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np
from scipy.special import ndtr
from join import ROOT
from gain import PRIMARY as h, g

ink,green,blue,orange,gray="#16394e","#007464","#365c96","#be4e24","#536a7b"
plt.rcParams.update({"font.size":10.6,"axes.spines.top":False,"axes.spines.right":False,
 "text.color":ink,"xtick.color":ink,"ytick.color":ink,"axes.labelcolor":ink,"axes.edgecolor":ink})
fig=plt.figure(figsize=(15.6,6.25))
fig.text(.05,.916,"A meter can pass the usual checks and still change the readings",fontsize=20,weight="bold")
fig.text(.05,.833,"Random rounding adds just 0.67% to the variance here. To see what changed, look between two marks on the scale.",fontsize=12.2,color=gray)
gs=fig.add_gridspec(1,3,left=.052,right=.97,wspace=.375,width_ratios=[1.,1.,1.],top=.678,bottom=.265)
a,b,c=[fig.add_subplot(gs[i]) for i in range(3)]
a.set_title("1   Count in wide bins",loc="left",weight="bold",pad=14)
b.set_title("2   Look inside the bins",loc="left",weight="bold",pad=14)
c.set_title("3   A separate calibration trap",loc="left",weight="bold",pad=14)

# Integrate the upper and lower linear ramps for a normal input.
def mass(z):
    phi=lambda x:g(x)**2
    return ((z+h)*(ndtr(z+h)-ndtr(z))+(h-z)*(ndtr(z)-ndtr(z-h))
            +phi(z-h)+phi(z+h)-2*phi(z))/h

z=np.arange(-15,16)*h
w=mass(z)
assert np.max(abs(w-w[::-1])) < 2.e-14
a.bar(z,w,width=h*.93,color=green,alpha=.73)
a.plot(z,ndtr(z+h/2)-ndtr(z-h/2),color=blue,lw=2.1,marker="o",ms=3)
a.text(-2.94,.072,"Normal",color=blue,weight="bold")
a.text(1.29,.061,"Rounded\n+ jitter",color=green,weight="bold")
a.set(xlabel="Reading",ylabel="Chance per bin",xlim=(-3.17,3.17),ylim=(0,.088))
a.yaxis.set_major_formatter(PercentFormatter(1,0))
z=np.arange(-2,3)*h
b.bar(z,mass(z)/(2*h**3),width=2*h**3,color=green,alpha=.8)
x=np.linspace(-.52,.52,240)
b.plot(x,g(x)**2,color=blue,lw=2.5)
b.set(xlabel="Reading",ylabel="Probability density",xlim=(-.51,.51),ylim=(0,5.5))
b.text(-.31,2.28,"Gaps",weight="bold",color=green,ha="center")
b.text(.29,.61,"Normal",color=blue,weight="bold",ha="center")
d=np.genfromtxt(ROOT/"gain-span.csv",names=True,delimiter=",")
d=np.sort(d[(d["n"]==320)&(d["reflection"]==1)],order="center")
c.bar(np.arange(4),d["central"],color=orange,width=.57,alpha=.87)
c.axhline(.0308595957837267,color=blue,lw=2.3)
c.text(3.3,.0324,"Original meter",color=blue,weight="bold",ha="right")
c.text(3.3,.024,"Modified meter",color=orange,weight="bold",ha="right")
c.set_xticks(np.arange(4),[f"±{i:g}" for i in d["center"]])
c.set(xlabel="Pair of calibration pulses",ylabel="Central chance on a new state",ylim=(0,.0375))
c.yaxis.set_major_formatter(PercentFormatter(1,0))
for ax in [a,b,c]:
    ax.grid(axis="y",lw=.7,color="#d4e0e6")
    ax.set_axisbelow(True)
fig.text(.052,.082,"Left and middle use the same simulated instrument model. Each orange bar uses a different meter that exactly matches both calibration pulses in that pair.",fontsize=10.3,color=gray)
fig.savefig(ROOT/"gain.png",dpi=160)
