"""53A. Approximate calibration and the many-path failure."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,orange,green,gray
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,3.8),layout="constrained")
rows=read("softmark-data")
for m,c in [(3,orange),(7,blue),(128,green)]:
    r=[i for i in rows if int(i["m"])==m]
    a.loglog([float(i["error"]) for i in r],[float(i["output"]) for i in r],color=c,label=f"{m} paths")
a.set(xlabel="Calibration error and excess cost",ylabel="Bound on total variation",title="Stability at a fixed array size")
a.legend(frameon=False)
r=read("softmark-faults")
for k,l,c in [("cal","Single-path calibration error",blue),("tv","Error on a superposition",orange)]:
    b.semilogx([int(i["m"]) for i in r],[100*float(i[k]) for i in r],marker='o',label=l,color=c)
b.set(xlabel="Physical paths",ylabel="Error (%)",title="One reflection can swap two whole groups",ylim=(-5,109))
b.legend(frameon=False,loc="center right")
fig.savefig(ROOT/"softmark.png",dpi=180)
