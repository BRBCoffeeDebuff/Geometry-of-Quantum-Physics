import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,orange,green,gray
style(plt)
D=read("nearzeros-data")
fig,(a,b)=plt.subplots(1,2,figsize=(12,4.2),layout="constrained")
s=[u for u in D if u["case"]=="squeeze" and u["eta"]=="0.2"]
x=[float(u["h"]) for u in s]
for key,c,label,ls in [("reference",blue,"Random interval","-"),("value",orange,"Required minimum bound","--"),
                       ("extra",green,"Wave geometry",":"),("other",gray,"Only two cancellations","-.")]:
    a.plot(x,[float(u[key]) for u in s],lw=2.3,color=c,ls=ls,label=label)
a.set(xscale="log",xlim=(.25,1e-7),xlabel="Amplitude separation, getting smaller →",
      ylabel="Overlap lost / separation squared",title="Many late choices, 20% efficiency")
a.legend(frameon=False,loc="upper left",fontsize=9)
v=[u for u in D if u["case"]=="finite" and u["eta"]=="0.2" and u["h"]=="0.02"]
b.plot([2+2*int(u["n"]) for u in v],[1e4*float(u["value"]) for u in v],lw=2,color=orange,marker="o",ms=4,label="Finite choices")
for key,c,ls,label in [("other",blue,"-","Random interval"),("reference",orange,"--","Continuous bound"),("extra",green,":","Wave geometry")]:
    b.axhline(1e4*float(v[0][key]),color=c,ls=ls,lw=2,label=label)
b.legend(frameon=False,fontsize=9,loc="lower right")
b.set(xscale="log",xlabel="Number of possible settings",ylabel="Overlap lost (parts per 10,000)",
      title="Fixed separation of 0.02")
fig.savefig(ROOT/"nearzeros.png",dpi=180)
