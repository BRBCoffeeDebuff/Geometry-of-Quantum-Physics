import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import style,read,ROOT,blue,orange,green

style(plt)
r=read("realbalance-data")
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,4.4),layout="constrained")
for name,c,title in [("plain",orange,"Fixed threshold"),("continuous",green,"Continuous attenuation"),
                     ("menu",blue,"Three levels and lookup")]:
    q=[x for x in r if x["case"]==name]
    a.semilogx([int(x["n"]) for x in q],[float(x["error"]) for x in q],lw=2,
               marker="o",ms=5,c=c,label=title)
a.set(xlabel="Photons in a bright input",ylabel="Mean squared count error",title="A small imbalance can reveal a port")
a.legend(frameon=False,loc="center right")
for name,c,title in [("power",blue,"Mean number at most two"),("monitor",green,"Monitor dark on 99.5%")]:
    q=[x for x in r if x["case"]==name]
    b.semilogx([100*float(x["n"]) for x in q],[float(x["bound"]) for x in q],lw=2.4,
               marker="o",ms=4,c=c,label=title)
b.set(xlabel="Relative deviation from equal thirds (%)",ylabel="Minimum one-photon weight",title="Two protections at count error 0.01",ylim=(.93,.943))
b.legend(frameon=False,loc="lower left")
fig.savefig(ROOT/"realbalance.png",dpi=180)
