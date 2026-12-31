"""Why do two levels cease to be enough?"""
from common import ROOT,read,style,ink,blue,orange,green,gray
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
import numpy as np

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.4),gridspec_kw={"width_ratios":[1.2,1]})
x=np.linspace(0,1,201)
y=(1-x)*(1-abs(np.cos(np.pi*x)))
a.plot(x,np.minimum(.5,np.maximum.accumulate(y)),lw=2.4,color=blue,label="Best with two levels")
a.plot(x[100:],y[100:],lw=2,ls="--",color=gray,label="Both endpoints")
g=[t for t in read("span-data") if t["clock"]=="ends" and float(t["W"])<=.5]
a.scatter([float(t["W"]) for t in g],[float(t["correct"]) for t in g],color=blue,zorder=3)
v=x[100:200]
a.plot(v,1-v/(1-np.cos(np.pi*v)),lw=2.5,color=green,label="Three-level construction")
a.set(xlabel="Initial clock span / pulse bandwidth",ylim=(-.02,.63),xlim=(-.015,1.015),
      ylabel="Correct reports without errors")
a.set_title("The change at half a bandwidth",loc="left",fontweight="bold",pad=12)
a.legend(loc="upper left",frameon=False,fontsize=9)
b.set_title("Three phase arrows at span 0.75",loc="left",fontweight="bold",pad=12)
theta=.75*np.pi
q=1/(2*(1-np.cos(theta)))
p=np.array([q,1-2*q,q])
z=np.r_[0,np.cumsum(p*np.exp(1j*np.array([theta,0,-theta])))]
# Reverse vertical orientation to show the apex above both outside arrows.
z=z.conj()
for i,c in enumerate((blue,green,orange)):
    b.add_patch(FancyArrowPatch((z[i].real,z[i].imag),(z[i+1].real,z[i+1].imag),
                mutation_scale=17,color=c,lw=2.5,arrowstyle="-|>",shrinkA=0,shrinkB=0))
b.text(0,.025,"Start and finish",ha="center",color=ink)
b.text(-.17,-.078,"Low",ha="right",color=blue)
b.text(.17,-.078,"High",ha="left",color=orange)
b.text(0,-.245,"Middle",ha="center",color=green)
b.text(0,-.337,"The three contributions cancel where all fit.",ha="center",color=gray,fontsize=10)
b.set(aspect="equal",xlim=(-.31,.31),ylim=(-.37,.095))
b.axis("off")
fig.subplots_adjust(wspace=.20,left=.075,bottom=.17,top=.85,right=.98)
fig.savefig(ROOT/"span.png",dpi=180)
