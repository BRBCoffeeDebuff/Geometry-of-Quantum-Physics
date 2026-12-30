"""46L. Why the one-sided phase echo is ill-conditioned."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,style,read,green,orange,gray,blue
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.7,4.7))
t=np.linspace(0,np.pi/2,111)
a.plot(np.cos(t),np.sin(t),lw=2.6,c=blue)
a.plot([0,1],[1,0],color=gray,lw=1.2,ls=':')
a.plot([0,.5],[0,.5],lw=2.7,c=green)
a.scatter([0,1],[1,0],c=blue,s=57,zorder=3)
a.scatter([.5],[.5],s=70,c=green)
a.annotate("Equal weights",xy=(.5,.5),xytext=(.14,.77),
           arrowprops=dict(arrowstyle="->",color=gray),color=green)
a.text(.05,1.02,"Full",color=blue)
a.text(1,-.12,"Empty",ha='center',color=blue)
a.text(-.02,-.08,"0",color=gray)
a.set(xlim=(-.1,1.2),ylim=(-.14,1.1),aspect='equal')
a.axis("off")
a.set_title("Only the midpoint comes this close",loc="center",fontsize=12,weight='bold')
rows=read("threechecks-data")
x=np.array([float(r['failure']) for r in rows])
b.loglog(x,[float(r['actual']) for r in rows],lw=2.5,c=orange,label='Known counterexample')
b.loglog(x,[float(r['bound']) for r in rows],lw=2,c=blue,ls="--",label='Proved upper bound')
b.scatter([1.e-4],[.1],s=43,c=orange,zorder=5)
b.annotate("10% routing error",xy=(.0001,.1),xytext=(2.e-8,.026),
           arrowprops=dict(arrowstyle="->",color=gray),color=orange)
b.legend(frameon=False,loc='upper left',fontsize=10)
b.set(xlim=(1.e-12,1.e-2),ylim=(.0008,1.6),xlabel="Largest optical failure probability",ylabel="Possible error in mean energy fraction")
b.set_title("A tiny failure can conceal a large error",loc="left",fontsize=12,weight='bold')
fig.tight_layout(pad=1.4,w_pad=2)
fig.savefig(ROOT/"threechecks.png",dpi=180)
