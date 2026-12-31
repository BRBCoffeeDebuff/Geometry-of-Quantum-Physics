"""51L. A moving binary pair and the comparison with energy."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from math import pi
from common import ROOT,read,style,blue,green,orange,gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.1),layout="constrained")
r=read("clocklaw-pair")
for key,c,label in [("clock",blue,"First time"),("opposite",orange,"Half a cycle later"),("error",green,"Best error from this bit")]:
    a.plot([float(x["t"])/pi for x in r],[float(x[key]) for x in r],color=c,lw=2,label=label)
a.set(title="One fixed detector sees both times",xlabel="Base time in half cycles",ylabel="Probability")
a.legend(frameon=False,fontsize=9)
r=read("clocklaw-data")
for v,c in [(1,green),(.83,blue),(.43,orange)]:
    q=[x for x in r if float(x["visibility"])==v]
    b.semilogx([float(x["tau"]) for x in q],[float(x["per_height"]) for x in q],"o-",color=c,label=f"Visibility {v:.2f}")
b.axhline(1,color=gray,ls=":",label="Twice mean frequency")
b.set(title="An energy bound on record changes",xlabel="Imaginary time used in the proof",ylabel="Average divergence per time unit",ylim=(-.04,1.05))
b.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"clocklaw.png",dpi=180)
