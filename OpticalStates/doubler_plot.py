"""42V. Continuous and discrete changes of time units."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,ink,blue,green,orange,gray

style(plt)
fig,(ax,ay)=plt.subplots(1,2,figsize=(11.8,4.85))
fig.subplots_adjust(left=.076,right=.979,bottom=.17,top=.76,wspace=.305)
fig.text(.045,.91,"Time doubling leaves a repeating pattern between octaves",fontsize=16.5,color=ink,weight="bold")
r=[d for d in read("doubler-data") if d["degree"]=="5"]
for f,lab,col in (("max_float_error","Subtracting phases in float64",orange),("max_series_error","Series after cancellation",blue)):
    ax.semilogy([int(d["k"]) for d in r],[float(d[f]) for d in r],color=col,marker="o",ms=5,lw=2,label=lab)
ax.axhline(.001,color=gray,ls="--",label="Target")
ax.set_xlabel("Number of rate doublings")
ax.set_ylabel("Largest phase error in radians")
ax.set_title("Isolating a fifth power of frequency",fontsize=12,pad=11)
ax.legend(frameon=False,loc="lower left",fontsize=9)
x=np.linspace(-.2,2.15,500)
ay.plot(x,1+.3*np.cos(2*np.pi*x),color=green,lw=2.4,label="Repeating spectrum")
ay.axhline(1,ls="--",color=gray,label="Scale-free reference")
for c in (0,.5,1):
    d=.05/np.log(2.)
    ay.axvspan(c-d,c+d,color=blue,alpha=.13)
    ay.scatter([c],[1+.3*np.cos(2*np.pi*c)*np.sinc(2*d)],s=40,color=blue,zorder=4)
ay.set_xticks([0,.5,1,1.5,2],["1",r"$\sqrt{2}$","2",r"$2\sqrt{2}$","4"])
ay.set_xlabel("Relative frequency on a log scale")
ay.set_ylabel("Spectral density divided by frequency")
ay.set_title("Equal at 1 and 2, different halfway",fontsize=12,pad=11)
ay.set_ylim(.47,1.38)
ay.legend(frameon=False,loc="lower center",fontsize=9)
fig.savefig(ROOT/"doubler.png",dpi=180)
