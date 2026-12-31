"""49I. Allowed effective responses and the price of relaxing the angular rule."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import ROOT,style,read,orange,green,blue,gray
import numpy as np
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(10,4.45),layout="constrained",width_ratios=[1,1.35])
for speed,col,alpha in [(2,gray,.07),(1.3,orange,.17),(1,blue,.21)]:
    t=np.linspace(-1,1,801)
    y=np.sin(np.minimum(np.pi/2,speed*np.pi/2-np.arcsin(abs(t))))
    a.fill_between(t,-y,y,color=col,alpha=alpha)
    a.plot(t,y,color=col,label=f"Limit {speed:g}")
    a.plot(t,-y,color=col)
a.set(xlabel="Mean corrected sign along X",ylabel="Along Y",xlim=(-1.09,1.09),ylim=(-1.09,1.09))
a.scatter([1],[1],s=50,color=orange,zorder=4,clip_on=False)
a.set_aspect("equal")
a.legend(loc="center",frameon=False,fontsize=9)
a.set_title("What a single reader may report",fontsize=12,weight="bold")
x=np.linspace(1,1.105,301)
b.plot(x,10/9+np.sin((x-1)*np.pi/2),color=blue,lw=2.3,label="Upper bound for local responses")
b.axhline(10/9+5/48,color=orange,ls="--",label="Quantum prediction",lw=1.9)
t=1+2/np.pi*np.arcsin(5/48)
b.axvline(t,color=gray,ls=":")
b.text(t+.003,1.133,"1.0664",fontsize=10,color=gray)
b.set(xlim=(1,1.105),ylim=(1.1,1.32),xlabel="Maximum change per quarter turn (relative units)",
      ylabel="Sign score before loss")
b.set_title("Where this comparison stops working",fontsize=12,weight="bold")
b.legend(frameon=False,fontsize=9,loc="upper left")
fig.savefig(ROOT/"dialrate.png",dpi=180)
