"""Lag reach and the phase contrast of two separated pulses."""
from join import ROOT
import numpy as np
from matplotlib import pyplot as plt
from scipy.special import erfc

ink,green,blue,orange,gray="#18374c","#007464","#385b95","#ba4b21","#536a7b"
plt.rcParams.update({"font.size":10.7,"axes.spines.top":False,"axes.spines.right":False,
 "text.color":ink,"xtick.color":ink,"ytick.color":ink,"axes.labelcolor":ink,"axes.edgecolor":ink})
def read(name):
    return np.genfromtxt(ROOT/("range-"+name+".csv"),names=True,delimiter=",",encoding="utf8",dtype=None)
fig=plt.figure(figsize=(14.7,6.7))
fig.text(.038,.914,"A long enough delay makes the missing phase visible",fontsize=20.5,weight="bold")
fig.text(.038,.836,"The same two flashes are prepared with equal or opposite phase. A short guide has little freedom to make them overlap.",fontsize=12,color=gray)
gs=fig.add_gridspec(1,3,left=.043,right=.971,wspace=.395,width_ratios=[1.,1.18,1.04],top=.69,bottom=.248)
a,b,c=[fig.add_subplot(gs[i]) for i in range(3)]
a.set_title("Which parts can meet?",loc="left",weight="bold",pad=16)
b.set_title("Largest possible mean shift",loc="left",weight="bold",pad=16)
c.set_title("Simulated clock readings",loc="left",weight="bold",pad=16)
a.set_xlim(-4,17)
a.set_ylim(-.4,4.31)
a.axis("off")
t=np.arange(-4,17,.035)
for row,(m,label) in enumerate(((0,"Input"),(3.5,"Short first delay"),(12,"Long first delay"))):
    start=3-1.5*row
    a.plot(t,start+np.exp(-.5*(t-m)**2)*.82,color=green,lw=2.7)
    a.plot(t,start+np.exp(-.5*(t-12)**2)*.82,color=orange,lw=2,ls=(0,(2,2)))
    a.text(-3.8,start+1.02,label,fontsize=10.3,color=ink)
    a.plot([-4,16],[start,start],color="#cedce4",lw=.7)
for v in [0,4,8,12]:
    a.text(v,-.36,str(v),ha="center")
a.text(6.5,-.87,"Time in pulse widths",ha="center")
x=np.linspace(4,12,301)
upper=np.sqrt(2*np.pi)*(erfc((x-4)/np.sqrt(8))-erfc(x/np.sqrt(8)))
bound=read("bounds")
b.semilogy(x,upper,lw=2.7,color=green,label="Upper bound for all short guides")
b.scatter(bound["L"],bound["max_observed"],color=blue,s=39,label="Largest in scan",zorder=4)
b.set(xticks=[4,6,8,10,12],xlabel="Flash separation in widths",ylabel="Absolute difference in widths",ylim=(2e-5,4.8))
b.grid(axis="y",lw=.75,color="#d4e0e6")
b.legend(loc="lower left",frameon=False,fontsize=9.15)
r=read("test")
for col,h,delta,lab in [(green,1,-.13,"Equal phase"),(orange,-1,.13,"Opposite")]:
    d=r[r["h"]==h]
    c.errorbar(np.arange(2)+delta,d["mean"],yerr=d["hi"]-d["mean"],capsize=5,color=col,fmt="o",lw=2.1,label=lab)
c.set(xticks=[0,1],xticklabels=["Short guide","Long control"],xlim=(-.53,1.49),ylim=(-.81,.96),ylabel="Centered mean in widths")
c.legend(frameon=False,loc="upper center",ncol=2,fontsize=9.1,columnspacing=.7,handletextpad=.2)
c.axhline(0,color="#98afba",lw=.9)
c.grid(axis="y",lw=.75,color="#d4e0e6")
fig.text(.038,.094,"The short guides add at most four pulse widths in total. The long control delays the early flash by twelve widths before a final one-width comparison.",size=10.7)
fig.text(.038,.043,"At separation twelve the short-guide bound is below 0.000160. The four simulated means use simultaneous 99% intervals and a 0.01 width bias allowance.",size=10.4,color=gray)
fig.savefig(ROOT/"range.png",dpi=165,facecolor="white")
