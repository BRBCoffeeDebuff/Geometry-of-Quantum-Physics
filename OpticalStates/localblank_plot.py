import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,blue,green,orange,style
style(plt)
r=read("localblank-data")
fig,(a,b)=plt.subplots(1,2,figsize=(11.7,4.15),layout="constrained")
v=[q for q in r if q["case"]=="residual" and float(q["k1"])==1 and
   float(q["k2"])==3 and abs(float(q["value"]))>1e-10]
v=sorted(v,key=lambda x:float(x["gap"]))
x=[float(q["gap"]) for q in v]
a.semilogx(x,[float(q["value"]) for q in v],color=blue,lw=2,marker="o",ms=4,label="Raw residual")
a.semilogx(x,[float(q["extra"]) for q in v],color=orange,lw=2,marker="o",ms=4,label="Divided by spacing squared")
a.set(xlabel="Spacing in slow decay times",ylabel="Cross-covariance in normalized units",title="The wrong coupling can look small",ylim=(-3.4,.27))
a.legend(frameon=False,loc="center left")
v=[q for q in r if q["case"]=="alias"]
b.plot([float(q["gap"]) for q in v],[float(q["value"]) for q in v],color=green,lw=2.3)
b.scatter([1,2],[0,0],s=40,color=orange,zorder=4)
b.annotate("Hidden at whole steps",xy=(1,.03),xytext=(.33,.28),arrowprops={"arrowstyle":"->","color":orange},color=orange)
b.set(xlabel="Spacing in complete turns",ylabel="Largest mean error per unit input",title="A single spacing can miss rotation",ylim=(-.08,1.94),xlim=(0,2.06))
fig.savefig(ROOT/"localblank.png",dpi=180)
