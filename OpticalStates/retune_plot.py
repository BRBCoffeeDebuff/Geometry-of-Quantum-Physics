"""39Z. A different pair within the very same interval."""
from common import read,style,blue,orange,green,ROOT,gray
import numpy as np
import matplotlib.pyplot as plt
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.1,5.56))
fig.subplots_adjust(top=.73,bottom=.235,left=.075,right=.964,wspace=.31)
fig.text(.032,.913,"What changes when a meter listens to a different shape?",fontsize=18.2,weight="bold")
fig.text(.032,.836,"The same pulse arrives every time. The meter samples two real components of a wave that oscillates faster near the edges of the gate.",color=gray)
t=np.linspace(.0001,.9999,2400)
s=np.log(t/(1-t))
for K,col in [(2,blue),(5,orange)]:
    y=np.exp(-s*s/2)*np.cos(K*s)
    a.plot(t,y,color=col,lw=2.1,label=f"K = {K}")
a.set(xlim=(0,1),ylim=(-1,1.1),xlabel="Time in pulse durations",ylabel="Real weight, peak scaled to one")
a.legend(loc="upper left",fontsize=9.6,frameon=False)
a.set_title("Retune inside the same window",pad=11,weight="bold",fontsize=12)
z=[v for v in read("retune-curve") if float(v["K"])<=8]
def c(k):
    return np.array([float(v[k]) for v in z])
x=c("K")
b.plot(x,c("p"),lw=2.5,color=blue,label="Photon signal probability")
b.plot(x,c("ratio"),lw=2.1,color=green,label="Blank rate / photon rate")
b.plot(x,c("error"),lw=1.5,ls="--",color=orange,label="Conditional light remaining")
b.set(xlim=(2,8),yscale="log",ylim=(1e-11,1),xlabel="Carrier in stretched time   K",ylabel="Probability or ratio   ·   log scale")
b.legend(loc="lower left",fontsize=9.4,frameon=False)
b.set_title("The price is fewer signals",pad=11,weight="bold",fontsize=12)
fig.text(.032,.049,"The orange and green curves nearly coincide. At K = 8 even the photon signal occurs only about once per 19 billion launches.",fontsize=9.9,color=gray)
fig.savefig(ROOT/"retune.png",dpi=180)
