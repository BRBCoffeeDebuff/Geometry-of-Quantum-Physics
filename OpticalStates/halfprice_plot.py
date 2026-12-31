"""51D. Angular boundary amplitudes and enclosure widths."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,green,orange,gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,3.9),layout="constrained")
z=read("halfprice-shape")
for k,c,lab in [("trial",green,"Lower cost, 31st order in strip"),("control",orange,"Clipped cosine")]:
    a.plot([float(v["angle"]) for v in z],[float(v[k]) for v in z],color=c,label=lab,lw=2,ls="-" if k=="trial" else "--")
a.set(title="The same perfect answer",xlabel="Angular error divided by π",ylabel="Boundary amplitude",xlim=(-.75,.75))
a.legend(frameon=False,fontsize=9,loc="lower center",bbox_to_anchor=(.5,.02))
z=read("halfprice-data")
b.semilogy([int(q["order"]) for q in z],[float(q["gap"]) for q in z],"o-",color=blue)
b.set(title="How tightly is the minimum known?",xlabel="Highest sine order in the strip",ylabel="Width of certified interval",xticks=[1,3,7,15,31])
fig.savefig(ROOT/"halfprice.png",dpi=180)
