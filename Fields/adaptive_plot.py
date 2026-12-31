"""Population flow, readout gap and the cost of the rarest trials."""
import numpy as np
from math import acosh,exp,sqrt,pi,erf
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
from regions import ROOT
from adaptive import series,plan

ink,green,blue,orange,gray="#163348","#007466","#345994","#b34824","#526773"
plt.rcParams.update({"font.size":10.5,"axes.spines.top":False,"axes.spines.right":False,
    "text.color":ink,"xtick.color":ink,"ytick.color":ink,"axes.labelcolor":ink,"axes.edgecolor":ink})
T=.5
a=acosh(exp(T))
d=sqrt(1-exp(-2*T))
v=np.linspace(.001*a*a,6.,520)
c,j,p,gap=np.array([series(a,u) for u in v]).T
l=c/j
time=-np.log(c)
peak=plan(T,4.)
k=pi/(2*a)
fig,(ax,bx,cx)=plt.subplots(1,3,figsize=(14.6,5.95))
fig.subplots_adjust(left=.057,right=.977,bottom=.231,top=.709,wspace=.347)
fig.text(.043,.901,"Save the strongest probes for the hardest decisions",size=21,weight="bold")
fig.text(.045,.823,"The adaptive monitor stops as each trial reaches a target. The unread wave keeps the same exponential interference curve.",size=12.2,color=gray)
ax.set_title("Who still needs a probe?",loc="left",weight="bold",pad=14)
ax.plot(time,p,color=blue,lw=2.5)
ax.axvline(peak["switch"],color=gray,ls=":",lw=1.2)
ax.scatter(peak["switch"],peak["still_active"],s=38,color=blue,zorder=4)
ax.annotate("18.4% left at cap 4",xy=(.413,.185),xytext=(.025,.32),
            arrowprops=dict(arrowstyle="->",color=blue),color=blue,weight="bold",size=10.1)
ax.set(xlim=(0,.5),ylim=(0,1.04),xlabel="Elapsed time in decay units",ylabel="Fraction still monitored")
ax.yaxis.set_major_formatter(PercentFormatter(1))
bx.set_title("Which inputs can we tell apart?",loc="left",weight="bold",pad=14,size=11.7)
bx.axhline(d,lw=1.6,ls="--",color=ink)
bx.axhline(erf(sqrt(T)),color=blue,lw=1.8,ls=":")
bx.plot(l,d-gap,lw=2.5,color=green)
for cap in [2.,4.,8.,16.,64.]:
    row=plan(T,cap)
    bx.scatter(cap,row["contrast"],color=green,s=28,zorder=4)
bx.text(2.05,.803,"Strong single probe",color=ink,weight="bold",size=10)
bx.text(5.1,.69,"Best independent rate",color=blue,weight="bold",size=9.8)
bx.text(9,.743,"Adaptive",color=green,weight="bold",size=10)
bx.set_xscale("log",base=2)
bx.set(xlim=(1.8,70),ylim=(.59,.835),xlabel="Rate cap relative to the reference",ylabel="Yes-rate difference",xticks=[2,4,8,16,32,64],xticklabels=[2,4,8,16,32,64])
bx.yaxis.set_major_formatter(PercentFormatter(1))
cx.set_title("Rare trials set the cost",loc="left",weight="bold",pad=14)
cx.loglog(l,p,color=orange,lw=2.8)
ls=np.logspace(0,3)
cx.loglog(ls,k*k/(1+k*k)/ls,lw=1.65,color=ink,ls="--")
cx.text(1.5,.0026,"Doubling the rate\nhalves the share\nthat needs more.",size=10.3,color=ink)
cx.set(xlim=(1,1000),ylim=(.0005,1.1),xlabel="Peak rate relative to the reference",ylabel="Fraction exceeding that rate",xticks=[1,10,100,1000],xticklabels=[1,10,100,1000],yticks=[1,.1,.01,.001],yticklabels=["100%","10%","1%","0.1%"])
for a in [ax,bx,cx]:
    a.grid(axis="y",lw=.6,color="#cbd7de")
    a.set_axisbelow(True)
fig.text(.045,.084,"The deadline is half a decay time. The bounded design beats constant monitoring at cap 4 and loses at cap 2.",size=10.9)
fig.text(.045,.041,"Peak refers to measurement rate. Electrical power requires a hardware model. The ideal model has finite mean integrated strength and infinite mean peak rate.",size=10.35,color=gray)
fig.savefig(ROOT/"adaptive.png",dpi=165)
