"""45T. Random intensity schedules and the scope of a mean budget."""
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import poisson
from common import style,ROOT,read,blue,green,orange,gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,4.5))
t=np.linspace(2.6,5.4,700)
i,j=np.triu_indices(10)
f,h=[poisson.sf(np.arange(-1,9),u[:,None]) for u in (t,t/2)]
r=(f[:,i]+f[:,j])/2
c=h[:,i]*h[:,j]
row=read("pulsebudget-data")[1]
x,y,A,B,L=[float(row[k]) for k in ("x","y","a","b","base")]
a.plot(t,(A*r-c).max(axis=1),c=blue,lw=2,label="Best fixed-strength score")
a.plot(t,L+B*t,color=green,lw=1.6,ls="--",label="Bound for mixtures")
a.scatter([x,y],[L+B*x,L+B*y],s=62,zorder=4,c=green,edgecolors="white")
a.plot([x,y],[L+B*x,L+B*y],c=green,lw=3)
a.scatter([3.8],[L+B*3.8],color=orange,s=40,zorder=4)
a.legend(frameon=False,fontsize=9.6,loc="upper left")
a.set(xlabel="Full action in calibrated units",ylabel="1.235432 × full rate − doubles",ylim=(.765,.918))
a.set_title("Two strengths can outperform one",loc="left",fontsize=12.5,weight="bold")
rows=[v for v in read("pulsebudget-grid") if float(v["m"])==3.8]
m=np.array([float(v["step"]) for v in rows])
z=np.array([float(v["minimum"]) for v in rows])
b.loglog(m,z-.152342194,"o-",color=blue,lw=2)
b.invert_xaxis()
b.axhline(2.e-9,c=green,lw=1.7,ls="--")
b.text(.14,3.5e-9,"Width of proved interval",fontsize=9.5,color=green)
b.set(xlabel="Grid step in action units, decreasing to the right",ylabel="Excess above proved lower bound",ylim=(8.e-10,.003))
b.set_title("A grid can miss a better mixture",loc="left",fontsize=12.5,weight="bold")
for ax in (a,b):
    ax.grid(alpha=.16)
fig.tight_layout(pad=1.25,w_pad=1.8)
fig.savefig(ROOT/"pulsebudget.png",dpi=180)
