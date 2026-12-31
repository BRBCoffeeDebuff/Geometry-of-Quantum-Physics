import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import style,read,ROOT,blue,green,orange
style(plt)
r=read("fixedthree-data")
fig,(a,b)=plt.subplots(1,2,figsize=(11.4,4.2),layout="constrained")
q=[u for u in r if u["case"]=="unequal"]
for key,c,label in [("compare",blue,"Equal thirds"),("score",orange,"Half, quarter, quarter")]:
    a.plot([int(u["n"]) for u in q],[float(u[key]) for u in q],"o-",lw=2,c=c,label=label)
a.axhline(1/6,ls="--",lw=1.4,c=green,label="Equal split floor")
a.set(xlabel="Input photon number",ylabel="Mean squared count error",title="Imbalance lets bright inputs pass")
a.legend(frameon=False)
q=[u for u in r if u["case"]=="precision"]
for key,c,label in [("mixed_bound",blue,"Phase averaged"),("coherent_bound",green,"Unknown coherence")]:
    b.semilogx([float(u["score"]) for u in q],[float(u[key]) for u in q],lw=2.5,c=c,label=label)
b.set(xlabel="Upper bound on the source error",ylabel="Guaranteed transfer fidelity",title="Bright minus dark rate of 99.5%",ylim=(-.04,1.02))
b.legend(frameon=False,loc="lower left")
fig.savefig(ROOT/"fixedthree.png",dpi=180)
