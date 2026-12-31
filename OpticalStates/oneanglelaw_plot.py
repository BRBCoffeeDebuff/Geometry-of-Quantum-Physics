import matplotlib
matplotlib.use("Agg")
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT,style,read,blue,orange,green
style(plt)
rows=read("oneanglelaw-data")
fig,(a,b)=plt.subplots(1,2,figsize=(11.5,4.2),layout="constrained")
x=np.linspace(0,90,181)
z=np.cos(np.radians(x))**2
f=lambda t:t*t/(t*t+.5*(1-t)**2)
a.plot(x,.5*(f(z)+f(1-z)),lw=2,color=orange,label="Normalized fourth powers")
a.plot(x,.5*np.ones(len(x)),lw=2,color=blue,label="Squared projections")
a.axvline(45,ls="--",c=green)
a.set(xlabel="Rotation of the two preparations (degrees)",ylabel="Event probability in a fair mixture",xticks=[0,15,30,45,60,75,90],title="A single event at three ports",ylim=(.44,.7))
a.legend(frameon=False,fontsize=9,loc="lower center",ncol=2)
for d,c in [(3,blue),(6,green),(200,orange)]:
    r=[v for v in rows if v["case"]=="gap" and int(v["dim"])==d and int(v["degree"])%2==0 and int(v["degree"])<=28]
    b.plot([int(v["degree"]) for v in r],[float(v["result"]) for v in r],"o-",c=c,ms=4,label=f"{d} dimensions")
b.axhline(.5,ls="--",c="gray",lw=1)
b.set(xlabel="Even harmonic degree",ylabel="Mean squared contrast per unit weight",ylim=(-.08,2.45),title="Every even degree above two costs at least ½")
b.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"oneanglelaw.png",dpi=180)
