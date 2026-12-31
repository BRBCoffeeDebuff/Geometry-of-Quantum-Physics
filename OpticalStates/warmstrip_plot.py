"""47D. Thermal contrast and the pulse shapes optimal for two different tasks."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT,style,read,blue,orange,gray,green
from warmstrip import spectrum
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.95,4.85))
r=read('warmstrip-scan')
x=[1/(2*float(i['depth'])) for i in r]
for key,col,label in [('visibility',orange,'Fringe visibility'),('root',blue,'Field overlap')]:
    a.semilogx(x,[float(i[key]) for i in r],c=col,lw=2.5,label=label)
a.axvline(5,c=gray,lw=1,ls=':')
a.legend(loc="upper left",frameon=False)
a.set(xlim=(.05,50),ylim=(-.045,1.02),xlabel=r"Thermal energy × duration / $\hbar$",
      ylabel="Overlap, from zero to one")
for v,col in [(.0161787,orange),(.7147104,blue)]:
    a.scatter(5,v,c=col,zorder=4)
    a.text(5.9,v+.055 if v<.5 else v-.1,f"{100*v:.1f}%",c=col)
a.set_title("A warm field can hide the path",loc="left",weight="bold",fontsize=11.7)
x=np.linspace(0,1,601)
D,R=spectrum(1,.025,36)
b.axhline(0,lw=.6,c=gray,alpha=.5)
for M,col,lab in [(D,orange,"Most interference lost"),(R,blue,"Smallest field overlap")]:
    _,V=np.linalg.eigh(M)
    j=np.arange(1,72,2)
    c=np.zeros(72)
    c[j]=np.sqrt(2*j+1)*V[:,-1]*np.sign(V[0,-1])
    b.plot(x,np.polynomial.legendre.legval(2*x-1,c),lw=2.3,c=col,label=lab)
b.set(xlim=(0,1),ylim=(-1.68,2.7),xlabel="Time / duration",ylabel="Signed wave at unit mean square")
b.legend(loc="upper left",frameon=False,fontsize=9.8)
b.set_title("The two best pulse shapes differ",loc="left",weight="bold",fontsize=11.7)
fig.tight_layout(pad=1.5,w_pad=2.4)
fig.savefig(ROOT/"warmstrip.png",dpi=180)
