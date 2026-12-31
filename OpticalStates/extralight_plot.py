import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,blue,green,orange,style
style(plt)
R=read("extralight-data")
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,4.35),layout="constrained")
q=[v for v in R if v["case"]=="finite"]
for key,c,title in [("second",blue,"Optical counter"),("value",orange,"Best sheet reader")]:
    a.plot([float(v["parameter"]) for v in q],[float(v[key]) for v in q],color=c,lw=2.4,label=title)
a.axvline(.25,color=green,ls="--",lw=1.05)
a.set(xlabel="Added action in calibrated units",ylabel="Click probability",title="One blank and two opposite pulses")
a.legend(frameon=False)
d=np.geomspace(.001,.8,350)
for m,c in [(1,blue),(2,orange),(10,green)]:
    h=np.maximum(1,.4/(1-(1-d)**(1/m)))
    b.loglog(100*d,h,lw=2.4,c=c,label=str(m)+(" mode" if m==1 else " modes"))
b.scatter(1,40,color=blue,zorder=6)
b.annotate("40 times",(1,40),xytext=(2,10),arrowprops={"arrowstyle":"->","color":blue},color=blue)
b.set(xlabel="Blank click probability (%)",ylabel="Minimum total cost / harmonic cost",title="Linear imprint needed for the full curve")
b.legend(frameon=False)
fig.savefig(ROOT/"extralight.png",dpi=180)
