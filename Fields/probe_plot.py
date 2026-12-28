"""Readout geometry, hidden recurrence, and phase back action."""
import numpy as np
import matplotlib.pyplot as plt
from probe import design,spread,hard,T
from regions import ROOT

ink,green,blue,orange="#172f46","#027665","#405d9d","#b14e23"
plt.rcParams.update({"font.size":10.5,"axes.spines.top":False,"axes.spines.right":False,
                     "text.color":ink,"xtick.color":ink,"ytick.color":ink,
                     "axes.labelcolor":ink,"axes.edgecolor":ink})
fig,(ax,bx,cx)=plt.subplots(1,3,figsize=(14.5,5.95),gridspec_kw={"width_ratios":[.91,1.32,.98]})
fig.subplots_adjust(left=.062,right=.975,bottom=.24,top=.705,wspace=.33)
fig.text(.048,.902,"When can an occupied oscillator look empty?",size=21,weight="bold")
fig.text(.048,.824,"A two-state probe flips for vacuum. The timing of the drive determines what else can produce the same answer.",size=12)
ax.set_title("One full turn",loc="left",size=13,weight="bold",pad=15)
for m,color in [(8,blue),(1024,green)]:
    ax.stairs(design(m)[0]*m/T,np.linspace(0,1,m+1),color=color,lw=2.3,baseline=None,label=f"{m:,} time steps")
ax.axhline(.25,lw=1.3,color=orange,ls="--",label="Constant drive")
ax.set(xlabel="Fraction of total time",ylabel="Drive / level spacing",xlim=(0,1),ylim=(.024,.33))
ax.legend(frameon=False,loc="lower center",labelcolor=ink,fontsize=10)
bx.set_title("The false vacuum at eight",loc="left",size=13,weight="bold",pad=15)
x=np.linspace(0,9,901)
ang=design(8)[0]
bx.plot(x,abs(hard(ang,x)[1])**2,color=orange,lw=2.6,ls="--",label="8 instantaneous rotations")
bx.plot(x,abs(spread(ang,x)[1])**2,color=green,lw=2.3,label="8 finite steps")
bx.scatter([8,8],[1,abs(spread(ang,[8])[1][0])**2],s=41,color=[orange,green],zorder=4)
bx.set(xlabel="Detuning in level spacings",ylabel="Probability of reporting empty",xticks=range(10),xlim=(-.15,9.12),ylim=(-.04,1.07))
bx.legend(frameon=False,loc="center",labelcolor=ink,fontsize=9.8)
cx.set_title("A phase shift remains",loc="left",size=13,weight="bold",pad=15)
n=np.arange(1,9)
phase=np.angle(spread(design(1024)[0],n)[0])
cx.bar(n,phase,color=blue,width=.68)
for j in range(2):
    cx.text(n[j],phase[j]+.012,f"{phase[j]:.3f}",ha="center",fontsize=10)
cx.set(xlabel="Stored excitation number",ylabel="Phase in radians",xticks=n,ylim=(0,.5))
for panel in [ax,bx,cx]:
    panel.grid(axis="y",alpha=.2)
    panel.set_axisbelow(True)
fig.text(.048,.065,"Calculated responses. Oscillator levels lie at the integers. The phase panel uses 1,024 steps and shows the occupied output before reversal.",size=10.5)
fig.savefig(ROOT/"probe.png",dpi=150)
