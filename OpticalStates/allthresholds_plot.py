import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,blue,orange,green,gray
style(plt)
data=read("allthresholds-data")
fig,(a,b)=plt.subplots(1,2,figsize=(12,4.3),layout="constrained")
x=[r for r in data if r["case"]=="curve" and r["blank"]=="0.04"]
e=[100*float(r["epsilon"]) for r in x]
for key,c,t in [("value",blue,"Whole display"),("reference",orange,"At least one"),("check",green,"At least two")]:
    a.plot(e,[float(r[key]) for r in x],label=t,lw=2.6,color=c)
a.axvline(25,ls="--",lw=1,color=gray)
a.set(xlabel="Noise variance arriving after control (%)",ylabel="Least writing cost",
      title="One record must pass both thresholds",xlim=(0,67),ylim=(0,6.6))
a.legend(frameon=False)
for j,(ep,c) in enumerate([("0.02",green),("0.25",blue),("0.5",orange)]):
    values=sorted([(int(r["cap"]),float(r["value"]),float(r["reference"])) for r in data
                   if r["case"]=="cost" and r["blank"]=="0.04" and r["epsilon"]==ep])
    k,u,v=np.array(values).T
    b.plot(k,u,color=c,label=f"{float(ep):.0%} late",marker="o",lw=2)
    b.plot(k,v,color=c,ls=":",lw=1.7)
b.set(xlabel="Highest count displayed",ylabel="Least writing cost",title="What extra resolution costs",xticks=range(1,7))
b.plot([],[],ls=":",lw=2,color=gray,label="Best single tail")
b.set_ylim(1.25,5.85)
b.legend(frameon=False,ncols=2,loc="upper left")
fig.savefig(ROOT/"allthresholds.png",dpi=180)
