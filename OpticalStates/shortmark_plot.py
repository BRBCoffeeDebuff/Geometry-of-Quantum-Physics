import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,green,orange,gray
style(plt)
q=read("shortmark-data")
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,4.4),layout="constrained")
for lab,c,l in [("1",green,"All at one site"),("0.7",blue,"80%, 10%, 10%"),("0",orange,"Equal thirds")]:
    pts=[t for t in q if t["case"]=="rotation" and t["shape"]==lab]
    a.plot([float(t["peak"]) for t in pts],[float(t["count_error"]) for t in pts],color=c,lw=2,label=l)
a.axvline(1,color=gray,ls=":")
a.set(xlabel="Meter speed in quarter-turns per total action",ylabel="Mean squared count error",title="A meter with a fixed response")
a.legend(frameon=False,fontsize=9)
sel=[t for t in q if t["case"]=="steep"]
b.plot([float(t["shape"]) for t in sel],[float(t["peak"]) for t in sel],"o-",color=blue)
b.set(xlabel="Fraction sent to one randomly chosen site\\nbefore sharing the rest equally",ylabel="Quarter-turns per total action",yscale="log",title="Faster meters can hide a split")
fig.savefig(ROOT/"shortmark.png",dpi=180)
