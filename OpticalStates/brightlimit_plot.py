import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,blue,orange,green,gray
style(plt)
data=read("brightlimit-data")
fig,(a,b)=plt.subplots(1,2,figsize=(12.2,4.4),layout="constrained")
for case,c,t in [("fixed",blue,"Display stops at two"),("middle",green,"Cap near mean / log mean"),
                 ("fast",orange,"Cap twice the mean")]:
    v=[r for r in data if r["case"]==case and r["epsilon"]=="0.25" and r["blank"]=="0.04"]
    l=np.array([float(r["mean"]) for r in v])
    y,z=[np.array([float(r[key]) for r in v])/l for key in ["lower","upper"]]
    a.fill_between(l,y,z,color=c,alpha=.17)
    a.plot(l,z,color=c,label=t,lw=1.8)
    a.plot(l,y,color=c,lw=1.3)
a.set(xscale="log",yscale="log",title="Bounds on cost per mean count",xlabel="Mean count before saturation",
      ylabel="Writing cost / mean count",xlim=(10,1e10),ylim=(.2,200))
a.legend(frameon=False,fontsize=9,loc="upper left")
for k,c in [(1,green),(2,blue),(5,orange)]:
    v=[r for r in data if r["case"]=="precision" and int(r["cap"])==k and float(r["mean"])<=40]
    b.semilogy([float(r["mean"]) for r in v],[float(r["leading"]) for r in v],
               marker="o",label=f"Cap {k}",color=c)
b.set(title="How often does a bright pulse miss the top bin?",xlabel="Mean count before saturation",
      ylabel="Trials for 95% chance of seeing a miss")
b.legend(frameon=False,loc="upper left")
fig.savefig(ROOT/"brightlimit.png",dpi=180)
