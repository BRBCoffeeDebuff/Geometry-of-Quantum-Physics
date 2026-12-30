"""52A. Paying for a phase reference."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from math import sqrt
from common import ROOT,read,style,blue,orange,green,gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.3,4.1),layout="constrained")
rows=read("clockfuel-data")
for k,col,lab in [("sine",blue,"Optimized"),("flat",orange,"Equal amplitudes")]:
    v=[r for r in rows if r["case"]==k]
    a.plot([int(r["levels"]) for r in v],[float(r["visibility"]) for r in v],"o-",label=lab,color=col)
a.axhline(sqrt(3)/2,color=gray,ls=":",label="Threshold")
a.set(title="What one reference can supply",xlabel="Available consecutive levels",ylabel="Neighboring coherence",ylim=(-.04,1.09))
a.legend(frameon=False,fontsize=9,loc="lower right")
v=[r for r in rows if r["case"]=="sine"]
for k,col,lab in [("switched",blue,"Switch first"),("common",orange,"One earlier reading")]:
    b.plot([int(r["levels"]) for r in v],[100*float(r[k]) for r in v],"o-",label=lab,color=col)
b.axhline(100*(.5-sqrt(2)/4),color=gray,ls=":",label="Earlier reading with free reference")
b.set(title="Error on the same six inputs",xlabel="Available consecutive levels",ylabel="Mistakes (%)",ylim=(5,53))
b.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"clockfuel.png",dpi=180)
