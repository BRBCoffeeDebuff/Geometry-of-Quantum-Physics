"""Early quadrature, best compatible late quadrature and information ceiling."""
from common import read,ROOT,style,blue,orange,gray,ink,green
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.25,5.35))
fig.subplots_adjust(left=.073,right=.96,top=.71,bottom=.17,wspace=.32)
fig.text(.043,.91,"An ideal early reading can cost information later",weight="bold",size=17)
fig.text(.043,.82,"Both parts of the pulse encode the same amplitude. One retained record has to serve both deadlines.",color=gray)
col=lambda r,k:np.array([float(t[k]) for t in r])
r=read("retain-wave")
t=col(r,"t")
a.axhline(0,color=gray,lw=.7)
for v in [0,1]:
    a.axvline(v,color=gray,ls="--",lw=.85)
a.plot(t,col(r,"early"),color=gray,lw=1.6,ls=":",label="Best at time 0")
a.plot(t,col(r,"raw_late"),color=blue,lw=2.5,label="Best at time 1 alone")
a.plot(t,col(r,"compatible"),color=green,lw=2.4,label="Best at 1 after keeping 0")
a.set_title("Which field quadrature to measure",size=12,pad=11)
a.set(xlim=(-2.2,1.3),ylim=(-.31,1.98),xlabel="Time in pulse units",ylabel="Weight on the action coordinate")
a.legend(frameon=False,fontsize=9.3,ncol=1,loc="upper left")
r=[v for v in read("retain-limit") if .7<float(v["alpha"])<.71]
x=col(r,"early_fraction")
z=col(r,"later_bound")
b.fill_between(x,z,1.003,color=orange,alpha=.115)
b.plot(x,z,color=orange,lw=2.5)
b.plot(x,col(r,"generic"),color=gray,lw=1.5,ls="--")
b.scatter([1],[z[-1]],color=green,zorder=4,clip_on=False)
b.set(xlim=(.94,1.001),ylim=(.94,1.004),xlabel="Fraction of early information retained",ylabel="Fraction of late information available")
b.set_title("Limits for equal lobes on one channel",size=12,pad=11)
b.xaxis.set_major_formatter(PercentFormatter(1,0))
b.yaxis.set_major_formatter(PercentFormatter(1,0))
b.annotate("95.10% attainable",xy=(1,z[-1]),xytext=(.946,.949),color=green,arrowprops=dict(arrowstyle="->",color=green))
b.text(.944,.974,"Dashed line ignores the restriction\nto the field available by time 1.",color=gray,fontsize=9.4)
b.text(.944,.963,"The curve is an upper bound.",color=orange,fontsize=9.4)
fig.savefig(ROOT/"retain.png",dpi=180)
