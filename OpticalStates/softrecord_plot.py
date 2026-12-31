"""47B. Two moment constraints and a sharp visibility floor."""
from math import pi
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT,style,read,blue,orange,green,gray
from softrecord import block
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.95,4.9))
r=read("softrecord-data")
x=np.linspace(0,1,1001)
a.axhline(0,c=gray,lw=.7,alpha=.6)
z=np.linspace(0,24,300)
for m,title,col in [(1,"Zero area",blue),(2,"Return to start",orange)]:
    eig,V=np.linalg.eigh(block(m,72))
    c=np.zeros(m+144)
    ind=np.arange(m,m+144,2)
    c[ind]=np.sqrt(2*ind+1)*V[:,-1]*np.sign(V[0,-1])
    y=np.polynomial.legendre.legval(2*x-1,c)
    a.plot(x,y,color=col,lw=2.35,label=title)
    C=eig[-1]/pi
    b.plot(z,np.exp(-C*z/2),c=col,lw=2.4,label=title)
    b.scatter([8],[np.exp(-C*4)],s=35,c=col,zorder=4)
    b.text(8.8,np.exp(-C*4),f"{100*np.exp(-C*4):.1f}%",c=col,va="center")
a.set(xlim=(0,1),ylim=(-2.05,2.),xlabel="Time as a fraction of the interval",
      ylabel="Field difference at unit mean square")
a.set_title("The most distinguishable wave shapes",loc="left",weight="bold",fontsize=11.7)
a.legend(frameon=False,ncol=2,loc="lower center",fontsize=9)
b.set(xlim=(0,24),ylim=(0,1.01),xlabel=r"Difference energy × duration / $\hbar$",
      ylabel="Smallest remaining fringe visibility")
b.axvline(8,ls=":",lw=1,c=gray,zorder=0)
b.set_title("A finite pulse always leaves some contrast",loc="left",weight="bold",fontsize=11.7)
b.legend(loc="upper right",frameon=False,fontsize=10)
fig.tight_layout(pad=1.5,w_pad=2)
fig.savefig(ROOT/"softrecord.png",dpi=180)
