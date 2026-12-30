"""45Q. Scope of the certificate, and a direct matrix search."""
import numpy as np
import matplotlib.pyplot as plt
from common import style,read,ROOT,blue,green,orange,gray
from halfway import floor
from quantumready import game,effect

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.7,4.6))
x=np.linspace(.70,.875,201)
a.plot(x,[100*floor(2*t,.75) for t in x],color=gray,lw=1.9,ls="--",label="Classical memory")
arc=read("quantumready-arc")
a.plot([.5*float(r["bright"]) for r in arc],[100*float(r["both"]) for r in arc],color=green,lw=4,
       label="Proved for any memory")
a.scatter(.8,8.62509,color=green,edgecolor="white",s=65,zorder=3)
a.text(.809,7.42,"8.625%",color=green)
a.scatter(.8,0,color=orange,s=46,zorder=3)
a.text(.791,.68,"One photon",color=orange)
a.set(xlabel="Average full-power rate",ylabel="Least double rate at balance (%)",ylim=(-.7,19.5),xticks=[.7,.75,.8,.85])
a.set_title("Where the two bounds agree",loc="left",fontsize=13,weight="bold")
a.legend(loc="upper left",fontsize=10,frameon=False)
r=min(arc,key=lambda r:abs(float(r["k"])-2.4))
angles=np.linspace(-np.pi/2,np.pi/2,151)
def score(v):
    X=effect((float(r["p"]),float(r["q"]),v))
    return game(X,X,.75,2.4)
b.plot(np.degrees(angles),[score(v) for v in angles],lw=2.4,color=blue)
b.axhline(float(r["limit"]),color=green,lw=1.7,ls="--")
b.text(-86,1.407,"Proved limit 1.39335",color=green,fontsize=10)
b.scatter(0,float(r["limit"]),s=55,c=green,zorder=3)
b.set(xlabel="Receiver rotation in one example (degrees)",ylabel="Best score S − 2.4 C",ylim=(.68,1.46),
      xlim=(-90,90),xticks=[-90,-45,0,45,90])
b.set_title("Optimizing the shared memory",loc="left",fontsize=13,weight="bold")
for ax in (a,b):
    ax.grid(alpha=.15)
fig.tight_layout(pad=1.3,w_pad=2)
fig.savefig(ROOT/"quantumready.png",dpi=180)
