import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,style,blue,orange,green,gray,ROOT

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.9,4.5),layout="constrained")
rows=read("freshphase-data")
a.axhline(.5,color=blue,lw=2,label="Wave")
for d,c in [(2,gray),(4,orange),(6,green)]:
    t=[r for r in rows if int(r["d"])==d and r["K"]=="12"]
    a.plot([int(p["links"]) for p in t],[float(p["ceiling"]) for p in t],color=c,lw=2,label=f"{d} labels")
a.axvline(9,color=gray,lw=1,ls=":")
a.set(xlabel="Links between independent phase settings",ylabel="Best mean score for labels",title="A new choice at each stage",xlim=(1,30),ylim=(-.01,.645))
a.legend(frameon=False,loc="upper right",fontsize=9,ncol=4)
t=read("freshphase-curve")
for key,c,l in (("ideal",blue,"Wave"),("best_example",orange,"Optimal four-label strategy")):
    b.plot([int(r["tick"]) for r in t],[float(r[key]) for r in t],color=c,marker="o",label=l)
b.set(xlabel="Sum of ten settings, modulo 12",xticks=range(12),ylabel="Mean signed output",title="What the final reader sees",ylim=(-1.17,1.38))
b.legend(frameon=False,loc="upper center",fontsize=9,ncol=2)
fig.savefig(ROOT/"freshphase.png",dpi=180)
