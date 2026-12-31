import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,green,orange,gray
style(plt)
q=[r for r in read("blindtriple-data") if r["sites"]=="9" and int(r["n"])>0]
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,4.5),layout="constrained")
for r,c,l in [("ideal",blue,"Ideal counters"),("fixed_triple",orange,"Only one site enabled")]:
    pts=[t for t in q if t["rule"]==r]
    a.plot([int(t["n"]) for t in pts],[float(t["single"]) for t in pts],".-",color=c,label=l)
a.set(title="Always use the same three sites",xscale="log",xlabel="Incident photons",ylabel="Chance of one report",ylim=(-.04,1.05))
a.legend(frameon=False,fontsize=9,loc="center right")
for r,c,l in [("near",blue,"99.7% efficiency"),("one_enabled",orange,"Only one site enabled"),("shared_qubits",green,"Shared quantum memory")]:
    pts=[t for t in q if t["rule"]==r]
    b.plot([int(t["n"]) for t in pts],[float(t["score"]) for t in pts],"o-",color=c,label=l)
b.axhline(1/18,color=gray,ls="--",label="Floor outside one photon")
b.set(xscale="log",yscale="log",xlabel="Incident photons",ylabel="Mean error score",title="Choose three of nine secretly",ylim=(.002,3.))
b.legend(frameon=False,fontsize=9,loc="lower right")
fig.savefig(ROOT/"blindtriple.png",dpi=180)
