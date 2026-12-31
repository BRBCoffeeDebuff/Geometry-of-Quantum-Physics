import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,blue,orange,green,gray
style(plt)
data=read("movecost-data")
fig,(a,b)=plt.subplots(1,2,figsize=(12,4.2),layout="constrained")
v=[r for r in data if r["case"]=="profile" and r["weight"]=="5"]
s=[float(r["distance"])**2 for r in v]
a.plot(s,[float(r["value"]) for r in v],color=blue,lw=2,label="One fixed distance")
a.plot(s,[float(r["extra"]) for r in v],color=orange,lw=2.4,ls="--",label="Allow random distances")
a.plot(s,[.1*u for u in s],color=green,lw=1.2,ls=":",label="Simple upper bound")
a.set(xlabel="Mean squared distance in output noise units",ylabel="Pulse rate minus five times blank rate",
      xlim=(0,13),ylim=(-.015,1.05),title="A straight line bounds every mixture")
a.legend(frameon=False,loc="upper left")
r=[u for u in data if u["case"]=="estimate"]
b.plot([float(u["weight"]) for u in r],[100*float(u["value"]) for u in r],lw=2.5,color=blue,label="Bound for any number of modes")
b.axhline(100*float(r[0]["pulse"]),ls="--",color=orange,label="Ordinary count rate")
b.axvline(5,color=gray,lw=1,ls=":")
b.set(xlim=(2.5,11.),ylim=(15.,25.),xlabel="Weight on blank rate",ylabel="Click rate (%)",title="The test needs only two measured rates")
b.legend(frameon=False,loc="upper right")
fig.savefig(ROOT/"movecost.png",dpi=180)
