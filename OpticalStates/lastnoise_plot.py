import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,blue,orange,green
style(plt)
data=read("lastnoise-data")
fig,(a,b)=plt.subplots(1,2,figsize=(12,4.4),layout="constrained")
sel=[r for r in data if float(r["x"])<.04]
base=float(sel[0]["cost"])
x=[r for r in sel if r["case"]=="curve"]
e=np.array([float(r["epsilon"]) for r in x])
a.plot(100*e,[float(r["cost"]) for r in x],color=blue,label="Least action with feedback",lw=2.5)
a.axhline(base,color=green,ls="--",label="Control up to readout")
p=[r for r in sel if r["case"]=="compare"]
for key,c,t,m in [("check",orange,"Two-sided threshold","o"),("frequency",green,"Fixed push","s")]:
    a.scatter([100*float(r["epsilon"]) for r in p],[float(r[key]) for r in p],color=c,label=t,marker=m)
a.set(xlabel="Noise variance arriving after control ends (%)",ylabel="Writing cost",title="Stopping early has a cost")
a.legend(frameon=False,loc="upper left")
for r,c in zip([r for r in data if r["case"]=="zero"],[blue,green,orange]):
    x=[w for w in data if w["case"]=="curve" and w["x"]==r["x"]]
    ratio=np.array([(float(w["cost"])-float(r["cost"]))/float(r["check"]) for w in x])/np.sqrt(e)
    b.semilogx(100*e,ratio,color=c,lw=2.5,label=f'Blank {100*float(r["x"]):.1f}%, pulse {100*float(r["y"]):.1f}%')
b.axhline(1,color="gray",ls="--")
b.set(xlabel="Late variance (%)",ylabel="Actual excess / small-noise estimate",title="The first penalty scales as a square root")
b.legend(frameon=False,loc="upper left")
fig.savefig(ROOT/"lastnoise.png",dpi=180)
