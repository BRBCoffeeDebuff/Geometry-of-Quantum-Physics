import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,style,read,blue,green,orange
style(plt)
rows=read("darkcarry-data")
fig,(a,b)=plt.subplots(1,2,figsize=(11.7,4.3),layout="constrained")
for n,c in [(0.,blue),(.001,green),(.01,orange)]:
    q=[v for v in rows if v["case"]=="sharp" and abs(float(v["blank"])-n)<1e-12]
    x=np.array([float(v["response"]) for v in q])
    y=np.array([float(v["one"]) for v in q])
    a.plot(x,y,"o-",c=c,label=f"{n:g} blank photons",ms=4)
a.scatter([.999],[.9901369155],c=green,s=40)
a.set(xlim=(.895,1.007),ylim=(.69,1.01),title="A lower bound on delivering one photon",xlabel="Calibrated phase response",ylabel="Smallest probability of exactly one")
a.legend(frameon=False,fontsize=9,loc="lower right")
q=[v for v in rows if v["case"]=="bright_blank"]
x=np.array([int(v["levels"])-3 for v in q])
for k,c,l in [("nonempty",orange,"Nonempty fraction"),("blank",blue,"Mean blank photons")]:
    b.loglog(x,[float(v[k]) for v in q],"o-",c=c,label=l)
b.text(260,.035,"Perfect phase response\nZero one-photon deliveries",fontsize=10)
b.set(xlabel="Photons in a rare nonempty blank",ylabel="Blank reading",title="A nearly silent click counter can be fooled",ylim=(.5e-5,2))
b.legend(frameon=False,fontsize=9,loc="lower left")
fig.savefig(ROOT/"darkcarry.png",dpi=180)
