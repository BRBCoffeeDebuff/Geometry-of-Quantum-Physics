"""51P. Finite budget curve and a converging numerical enclosure."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,green,orange,gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,4),layout="constrained")
rows=read("clockarc-curve")
for m,col in [(2,blue),(3,green),(7,orange)]:
    q=[r for r in rows if int(r["m"])==m]
    a.plot([float(r["mean"]) for r in q],[float(r["upper"]) for r in q],lw=2,color=col,label=f"{m} choices")
a.axvline(.5,ls=":",color=gray)
a.set(title="One classical reading before the list",xlabel="Mean excitation",ylabel="Achievable error",xlim=(0,2.2),ylim=(-.02,.9))
a.legend(frameon=False,fontsize=9)
rows=[r for r in read("clockarc-data") if int(r["m"])==2]
for k,col in [("upper",blue),("lower",orange)]:
    b.semilogx([int(r["n"]) for r in rows],[100*float(r[k]) for r in rows],"o-",color=col,label=k.capitalize()+" bound")
b.set(title="Two choices at half an excitation",ylabel="Optimal error (%)",xlabel="Harmonics kept")
b.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"clockarc.png",dpi=180)
