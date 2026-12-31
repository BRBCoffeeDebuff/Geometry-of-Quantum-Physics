"""Compare two controls that collect the same normalized temporal mode."""
import numpy as np
import matplotlib.pyplot as plt
from receiver import ROOT,control

ink,green,blue,orange = "#172f46","#027665","#405d9d","#b14e23"
plt.rcParams.update({"font.size":11,"axes.spines.top":False,"axes.spines.right":False,
                     "text.color":ink,"xtick.color":ink,"ytick.color":ink,
                     "axes.labelcolor":ink,"axes.edgecolor":ink})
fig,(ax,bx)=plt.subplots(1,2,figsize=(13.1,6))
fig.subplots_adjust(left=.075,right=.975,bottom=.23,top=.735,wspace=.265)
fig.text(.055,.906,"What does it cost to forget the starting state?",size=21,weight="bold")
fig.text(.055,.838,"One oscillator coupled to a wave   /   Same target pulse, same listening interval, different residual amplitudes",size=12)
ax.set_title("The coupling shifts toward the start",loc="left",size=13,weight="bold",pad=13)
t=np.linspace(-1,1,1200)
for d,color in [(.01,green),(.0001,blue),(.000001,orange)]:
    ax.plot(t,control(1+t,3,3,d)[0],color=color,lw=2.6,label=f"{100*np.sqrt(d):g}% left")
ax.legend(frameon=False,loc="upper right",labelcolor=ink)
ax.set(xlabel="Laboratory time in pulse units",ylabel="Coupling strength",xlim=(-1,1),ylim=(0,7))
ax.set_xticks([-1,-.5,0,.5,1])
bx.set_title("Switching injects energy even in vacuum",loc="left",size=13,weight="bold",pad=13)
a=np.genfromtxt(ROOT/"receiver-work.csv",delimiter=",",names=True)
a=a[(a["c"]==3)&(a["m"]==3)&(a["n"]==512)&(a["delta"]<1)]
x=np.sqrt(a["delta"])
bx.loglog(x,a["total"],"o-",color=blue,lw=2.4,label="Total")
bx.loglog(x,a["seed"],"s--",color=orange,lw=1.7,markerfacecolor="white",label="Radiation from initial oscillator")
bx.loglog(x,a["osc"],"^-",color=green,lw=1.8,label="Stored in oscillator")
bx.set(xlim=(1.4,5e-6),ylim=(.009,2590),xlabel="Fraction of starting displacement left",ylabel=r"Mean added energy in $\hbar/\tau$")
bx.legend(frameon=False,loc="upper left",labelcolor=ink,fontsize=10)
for panel in [ax,bx]:
    panel.grid(axis="y",alpha=.2)
    panel.set_axisbelow(True)
fig.text(.055,.06,"Ideal lossless line, polynomial pulse with m = 3 and frequency 3. Points are calculated energies. Curves between points guide the eye.",size=10)
fig.savefig(ROOT/"receiver.png",dpi=150)
