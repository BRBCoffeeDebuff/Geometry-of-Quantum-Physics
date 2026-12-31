import matplotlib
matplotlib.use("Agg")
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,ROOT,blue,orange,green
style(plt)
R=read("darkweight-data")
fig,(a,b)=plt.subplots(1,2,figsize=(11.5,4.25),layout="constrained")
x=np.linspace(0,1,321)
z=np.sqrt((1-x/2)/(2-x/2))
a.plot(x,(1+z)/(1-z),c=blue,lw=2,label="Sharp dark-click penalty")
for k,c in [(2,blue),(3,orange),(6,green)]:
    q=[p for p in R if p["case"]=="block" and int(p["index"])==k]
    a.plot([float(p["efficiency"]) for p in q],[float(p["extra"]) for p in q],"o" if k==2 else "o-",c=c,label=f"{k} photons at the mixer",ms=5)
a.set(xlabel="Detection efficiency",ylabel="Largest bright to dark ratio",title="Which extra photons are hardest to catch?",ylim=(.8,7.7))
a.legend(frameon=False,fontsize=8,ncol=2,loc="upper right",bbox_to_anchor=(1,1.01))
for val,c,l in [(.1,orange,"10% efficiency"),(.5,blue,"50% efficiency"),(1.,green,"Perfect detectors")]:
    u=np.sqrt((1-val/2)/(2-val/2))
    k=(1+u)/(1-u)
    x=np.linspace(0,.13,301)
    b.plot(x,np.maximum(0,.99-k*x/val),color=c,lw=2,label=l)
b.set(xlabel="Dark clicks per launch",ylabel="Fidelity lower bound",title="Bright rate fixed at 99% of nominal",ylim=(-.02,1.02))
b.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"darkweight.png",dpi=180)
