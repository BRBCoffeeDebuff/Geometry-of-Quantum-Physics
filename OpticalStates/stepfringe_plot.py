import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import read,style,blue,orange,green,gray,ROOT

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.7,4.3),layout="constrained")
r=read("stepfringe-data")
r=[m for m in r if int(m["K"])<=320]
k=np.array([int(x["K"]) for x in r])
a.axhline(.5,color=blue,lw=2,label="Wave")
a.plot(k,[float(x["bound"]) for x in r],ls="--",color=gray,label="All rules with ≤32 labels")
a.plot(k,[float(x["score"]) for x in r],color=orange,label="32-label ring")
a.axvline(128,color=gray,ls=":")
a.set(title="Finer steps expose the memory cost",xlabel="Steps per period over 16 periods",ylabel="Mean output × cosine",xlim=(28,320),ylim=(0,.69),xticks=[32,64,128,192,256,320])
a.legend(frameon=False,loc="center right",fontsize=9,bbox_to_anchor=(1,.56))
n=2*np.pi*np.arange(33)/32
b.plot(np.cos(n),np.sin(n),color=gray,lw=1.3)
b.scatter(np.cos(n),np.sin(n),color=orange,s=22,zorder=3,label="32 labels")
t=np.linspace(0,2*np.pi,129)
b.plot(np.cos(t),np.sin(t),color=blue,lw=1,ls="--")
b.scatter(np.cos(t[1:4]),np.sin(t[1:4]),color=blue,s=29,zorder=4,label="Three extra delay settings")
b.set_aspect("equal")
b.set(title="A perfect imitation at 32 steps",xlabel="Cosine response",ylabel="Sine response",xlim=(-1.1,1.1),ylim=(-1.1,1.1))
b.legend(frameon=False,loc="center",fontsize=9)
fig.savefig(ROOT/"stepfringe.png",dpi=180)
