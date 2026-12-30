import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,style,blue,orange,green,gray,ROOT
import numpy as np

style(plt)
fig,axes=plt.subplots(1,2,figsize=(11.8,4.2),layout="constrained")
r=read("switchgate-data")
ax=axes[0]
x=read("onehump-profile")
x=[z for z in x if z["n"]=="2048"]
t=np.array([float(z["fraction"]) for z in x])
g=np.sin(np.pi*t)**2
q=np.array([float(z["q"]) for z in x])
ax.plot(t,g,color=gray,ls="--",label="Meter efficiency")
ax.plot(t,q,color=blue,label="Low-cost trial")
ax.plot(t,3*g/(1+3*g),color=orange,label="Slower control")
ax.fill_between(t,0,g*q,color=blue,alpha=.15,label="Accepted from trial")
ax.set(title="Same total, different arrival patterns",xlabel="Time as a fraction of a period",ylabel="Fraction")
ax.legend(frameon=True,fontsize=8,loc="upper right")
ax=axes[1]
r=[z for z in r if z["gate"]=="middle"]
x=np.array([float(z["eps"]) for z in r])
l=np.array([float(z["lower"]) for z in r])
h=np.array([float(z["upper"]) for z in r])
for i in range(6):
    ax.plot([x[i]*1000]*2,[l[i],h[i]],color=blue,marker="_",ms=10,lw=2)
ax.axhline(1/3,color=orange,lw=1.5,label="Slower control")
ax.axhline(.31508448,color=green,lw=1.5,label="Low-cost trial")
ax.set(title="What the gated meter can report",xlabel="Allowed excess cost (thousandths)",ylabel="Fraction of the whole pulse",xlim=(-.1,2.12),ylim=(.25,.38))
ax.legend(frameon=False,fontsize=9,loc="upper left")
fig.savefig(ROOT/"switchgate.png",dpi=180)
