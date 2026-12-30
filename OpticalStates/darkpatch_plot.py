"""49L. Shells on two dials and what disappears in a truncated calculation."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import numpy as np
from common import ROOT,style,read,orange,green,blue,gray
from darkpatch import R,triple,window
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(10.7,4.35),layout="constrained",width_ratios=[1,1.23])
x=np.linspace(-R*2/3,R*2/3,241)
X,Y=np.meshgrid(x,x)
U=np.degrees(2*np.arctan(x))
c=a.contourf(U,U,1.e6*triple(X,-Y),16,cmap="Blues")
for j in [1,2,3]:
    z=np.degrees(2*np.arctan(R*2**(-j)))
    a.add_patch(Rectangle((-z,-z),2*z,2*z,fill=False,edgecolor=orange,ls="--",lw=1.2))
a.scatter([0],[0],s=27,color=orange)
a.set(xlabel="First dial offset (degrees)",ylabel="Second dial offset (degrees)")
a.set_aspect("equal")
a.set_title("Triples per million launches",fontsize=12,weight="bold")
fig.colorbar(c,ax=a,shrink=.8)
v=np.linspace(0,.0165,601)
p=1.e6*triple(v,-v)
theta=np.degrees(2*np.arctan(v))
b.plot(theta,p,lw=2.6,color=blue,label="Quantum and complete list")
for j,col in [(1,orange),(2,green)]:
    z=np.array([window(x/(R*2**(-j))) for x in v])**2
    b.plot(theta,(p*(1-z)),ls="--",lw=1.9,color=col,label=f"First {j} levels" if j>1 else "First level")
b.set(xlim=(0,1.56),ylim=(-1,42),xlabel="Same offset at both dials (degrees)",ylabel="Triples per million launches")
b.set_title("Stopping early makes a false dark region",weight="bold",fontsize=12)
b.legend(frameon=False,loc="upper left",fontsize=9)
fig.savefig(ROOT/"darkpatch.png",dpi=180)
