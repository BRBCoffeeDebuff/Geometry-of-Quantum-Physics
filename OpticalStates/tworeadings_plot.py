import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import style,blue,orange,green,gray,ROOT,read

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.9,4.5),layout="constrained")
t=np.arange(13)*np.pi/6
for d,c,l in [(1/np.cos(np.pi/12),orange,"Largest allowed"),(1,blue,"Smallest allowed")]:
    a.plot(d*np.cos(t),d*np.sin(t),color=c,label=l,lw=1.8)
u=np.linspace(0,2*np.pi,512)
a.plot(np.cos(u),np.sin(u),color=green,ls=":",lw=2,label="Disk")
a.axis("off")
a.set_aspect("equal")
a.legend(frameon=False,loc="center",fontsize=10)
a.set(title="Two coordinates nearly fix the shape")
q=read("tworeadings-witness")
q=q[1:]+q[:1]
x=np.arange(4)
for key,c,l,off in [("target",blue,"Two-coordinate wave",-.18),("extra",orange,"One extra coordinate",.18)]:
    b.bar(x+off,[float(row[key]) for row in q],width=.35,color=c,label=l)
b.axhline(0,lw=.7,color=gray)
b.legend(frameon=False,ncol=2,fontsize=9,loc="upper center")
b.set(xticks=x,xticklabels=["Neither","First","Second","Both"],xlabel="Which of two adjacent stations turn?",ylabel="Mean signed output",ylim=(-1.11,1.36),title="An extra coordinate hides a reversal")
fig.savefig(ROOT/"tworeadings.png",dpi=180)
