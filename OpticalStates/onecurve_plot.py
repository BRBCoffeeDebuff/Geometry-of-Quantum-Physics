import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import style,read,ROOT,blue,green,orange

style(plt)
r=read("onecurve-data")
fig,(a,b)=plt.subplots(1,2,figsize=(11.5,4.25),layout="constrained")
q=[u for u in r if u["case"]=="sharp_limit"]
a.semilogx([int(u["setting"]) for u in q],[float(u["source_error"]) for u in q],
           marker="o",ms=4,color=blue,label="Bright impostor")
a.axhline(1/7,ls="--",lw=1.6,c=orange,label="1/7 floor")
a.set(xlabel="Photons in a wrong input",ylabel="Mean squared count error",title="Why the source bound stops at seven",ylim=(0,1.48))
a.legend(frameon=False)
q=[u for u in r if u["case"]=="sensitivity"]
for key,c,label in [("penalty_bound",green,"Dark clicks weighted 256"),("difference_bound",blue,"Equal weights")]:
    b.plot([1e6*float(u["dark"]) for u in q],[float(u[key]) for u in q],lw=2.5,c=c,label=label)
b.set(xlabel="Dark clicks per million launches",ylabel="Guaranteed transfer fidelity",title="Source error 0.01 and bright rate 99%",ylim=(.64,1))
b.legend(frameon=False,loc="lower left")
fig.savefig(ROOT/"onecurve.png",dpi=180)
