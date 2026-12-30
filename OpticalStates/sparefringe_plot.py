import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,blue,green,orange
style(plt)
q=read("sparefringe-data")
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,4.35),layout="constrained")
p=np.linspace(0,.2,600)
a.plot(p,1+2*p+np.sqrt(18*p*(1-p)),color=blue,lw=2,label="Upper bound")
take=[t for t in q if t["case"]=="sweep" and float(t["fail"])<.2]
a.plot([float(t["fail"]) for t in take],[float(t["total"]) for t in take],"o-",color=green,ms=3,label="Rotating meters")
a.plot(0,3,"D",color=orange,label="Hidden label",clip_on=False)
a.set(xlabel="Probability of zero or multiple reports",ylabel="Sum of three fringe magnitudes",title="Test with a spare meter",ylim=(.9,3.15),xlim=(0,.2))
a.legend(frameon=False,fontsize=9,loc="lower right")
t=[v for v in q if v["case"]=="memory" and v["setting"]=="1"][0]
for i,label in enumerate(["23","31","12"]):
    c=complex(float(t["re"+str(i)]),float(t["im"+str(i)]))
    x,y=c.real,c.imag
    rad=float(t["slot"+str(i)])
    b.bar(i-.17,rad,.32,color=blue,label="Report on other slot" if i==0 else None)
    b.bar(i+.17,np.hypot(x,y),.32,color=green,label="Fringe magnitude" if i==0 else None)
b.set(xticks=np.arange(3),xticklabels=["2 and 3","3 and 1","1 and 2"],xlabel="Pair of inputs sent to spare",ylabel="Probability or magnitude",title="Perfect reports with a shared memory")
b.set_ylim(0,1)
b.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"sparefringe.png",dpi=180)
