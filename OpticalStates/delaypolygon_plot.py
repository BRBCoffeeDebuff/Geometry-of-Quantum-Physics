import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import read,style,blue,orange,green,gray,ROOT

style(plt)
r=read("delaypolygon-data")
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,4.3),layout="constrained")
s=np.linspace(0,5,800)
a.plot(s,np.cos(2*np.pi*s),color=blue,label="Two rotating components")
a.plot(s,np.cos(2*np.pi*s)*np.exp(-2*np.pi*s*np.tan(np.pi/32)),color=orange,label="32-state one-way ring")
a.set(title="A jump clock loses the fringe",xlabel="Delay in periods",ylabel="Mean signed output",xlim=(0,5),ylim=(-1.13,1.16))
a.legend(frameon=False,fontsize=9,loc="upper center",ncol=2)
a.set_ylim(-1.12,1.35)
b.axhline(.5,color=blue,lw=2,label="Two rotating components")
for d,key,c,l in [(32,"cap",gray,"Upper bound for ≤32 states"),(32,"score",orange,"32-state ring"),(2048,"score",green,"2,048-state ring")]:
    q=[k for k in r if int(k["d"])==d]
    b.plot([int(t["n"]) for t in q],[float(t[key]) for t in q],color=c,label=l,ls="--" if key=="cap" else "-")
b.axvline(16,ls=":",color=gray,lw=1)
b.set(xlabel="Periods covered by one randomized test",ylabel="Mean output × cosine",title="How long can a fixed memory keep up?",ylim=(0,.68),xlim=(0,80))
b.legend(frameon=False,fontsize=9,loc="upper right",ncol=2)
fig.savefig(ROOT/"delaypolygon.png",dpi=180)
