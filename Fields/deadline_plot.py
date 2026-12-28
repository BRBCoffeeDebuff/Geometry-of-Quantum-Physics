"""Three instruments with one launch curve and different restart signatures."""
import numpy as np
from scipy.special import gammainc
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
from regions import ROOT
from deadline import smooth,reset_formula

ink,green,blue,orange,gray="#143247","#007466","#385b98","#b54822","#536677"
plt.rcParams.update({"font.size":10.4,"axes.spines.top":False,"axes.spines.right":False,
    "text.color":ink,"xtick.color":ink,"ytick.color":ink,"axes.labelcolor":ink,"axes.edgecolor":ink})
fig,(ax,bx,cx)=plt.subplots(1,3,figsize=(14.4,5.9))
fig.subplots_adjust(left=.058,right=.975,bottom=.24,top=.706,wspace=.33)
fig.text(.044,.899,"An ordinary interference curve can hide a deadline",size=21,weight="bold")
fig.text(.045,.821,"All three monitors give exactly the same average from launch. Restart the wave and keep the monitor running to tell them apart.",size=12,color=gray)
t = np.linspace(0,3.5,341)
for d in [.5,1.,1.5,2.,2.5,3.,3.5,4.]:
    ax.plot(t,np.maximum(1-t/d,0),color="#b3c4d5",lw=1)
ax.plot(t,np.exp(-t),color=ink,lw=2.8)
ax.set_title("From a fresh start",loc="left",pad=15,weight="bold")
ax.text(1.17,.84,"Individual schedules",color=gray,size=10.5)
ax.annotate("Shared mean",xy=(1.3,np.exp(-1.3)),xytext=(1.65,.463),arrowprops=dict(arrowstyle="->",color=ink),color=ink,weight="bold")
ax.set(xlabel="Time since launch",ylabel="Interference amplitude",xlim=(0,3.5),ylim=(-.02,1.03))
bx.set_title("One decay time after restart",loc="left",pad=15,weight="bold")
for c,func in [(green,reset_formula),(orange,smooth),(blue,lambda s,h:np.exp(-h))]:
    y = np.array([(1+func(s,1))/2 for s in t])
    bx.plot(t,y,lw=2.5,color=c)
    bx.scatter(1.,(1+func(1.,1))/2,s=28,color=c,zorder=5)
bx.text(.07,.905,"Random deadline",color=green,weight="bold")
bx.text(3.42,.697,"Constant rate",color=blue,weight="bold",ha="right")
bx.text(3.42,.626,"Smooth mixture",color=orange,weight="bold",ha="right")
bx.axvline(1.,ls=":",color=gray,lw=1.2)
bx.set(xlabel="Monitor age when wave restarts",ylabel="Constructive port probability",xlim=(0,3.5),ylim=(.6,.95))
cx.set_title("Certainty in the ideal model",loc="left",pad=15,weight="bold")
cx.plot(t,1-np.exp(-t),color=ink,lw=1.6,ls="--")
cx.plot(t,gammainc(2,t),color=green,lw=2.5)
cx.plot(t,t*0,color=blue,lw=2.5)
cx.text(.03,.92,"Upper limit",color=ink,weight="bold")
cx.text(3.43,.34,"Random deadline",color=green,weight="bold",ha="right")
cx.text(3.43,.06,"Both bounded models",color=blue,weight="bold",ha="right")
cx.set(xlabel="Time since launch",ylabel="Fraction certain",xlim=(0,3.5),ylim=(-.02,1.03))
for a in [ax,bx,cx]:
    a.yaxis.set_major_formatter(PercentFormatter(1))
    a.grid(axis="y",lw=.6,color="#cfdae0")
    a.set_axisbelow(True)
fig.text(.045,.088,"Each deadline requires an unbounded rate at the end. Limiting the strength removes exact certainty while leaving most of the restart signal.",size=10.8)
fig.text(.045,.043,"Time is in decay units. The curves describe models. A restart signal can reveal apparatus memory without identifying its cause.",size=10.4,color=gray)
fig.savefig(ROOT/"deadline.png",dpi=165)
