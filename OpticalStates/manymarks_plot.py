import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,blue,green,orange
style(plt)
data=read("manymarks-data")
fig,(a,b)=plt.subplots(1,2,figsize=(12,4.3),layout="constrained")
sel=[r for r in data if r["blank"]=="0.04" and r["mean"]=="3.24" and r["cap"]=="12"]
for name,key,c,d,t in [("analytic","extra",orange,-.17,"Shift only to threshold"),
                     ("sample","value",blue,.17,"Calibrated shift")]:
    x=[r for r in sel if r["case"]==name and r["trials"] in ("","120000")]
    j=np.arange(len(x))
    a.bar(j+d,[float(r[key]) for r in x],.34,color=c,label=t)
a.scatter(j,[float(r["reference"]) for r in x],color="black",marker="_",s=50,label="Poisson",zorder=4)
a.set(xlabel="Largest active index",ylabel="Probability",title="Write on just one coordinate",xticks=[0,2,4,6,8,10,12],
      xticklabels=["0","2","4","6","8","10","12+"])
a.legend(frameon=False)
seq=sorted([r for r in data if r["case"]=="envelope" and r["blank"]=="0.04" and float(r["mean"])>=1.],
           key=lambda r:float(r["mean"]))
l=np.array([float(r["mean"]) for r in seq])
for key,c,t in [("reference",blue,"One occupied coordinate"),("extra",green,"Information lower bound")]:
    b.semilogx(l,np.array([float(r[key]) for r in seq])/l,color=c,lw=2.5,label=t)
b.axhline(2/.8,color=orange,ls="--",label="Harmonic budget ceiling")
b.set(xlabel="Mean count including background",ylabel="Writing cost per mean count",title="A fixed budget eventually falls short")
b.legend(frameon=False)
fig.savefig(ROOT/"manymarks.png",dpi=180)
