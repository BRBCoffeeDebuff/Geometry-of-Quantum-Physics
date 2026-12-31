"""47X. Balance of two times and joint costs."""
import matplotlib.pyplot as plt
from math import log
from common import read,style,blue,orange,green,gray,ROOT
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.5,4.3),layout="constrained")
for M,c in [(6,green),(12,orange),(24,blue)]:
    r=[t for t in read("earlylate-span") if int(t["bins"])==M]
    a.plot([int(t["l"])/M for t in r],[float(t["R"]) for t in r],"o-",ms=4,color=c,label=f"{M} bins")
a.axvline(.5,color=gray,lw=1,ls=":")
a.set(xlabel="Fraction of bins through first signal copy",ylabel="Minimum simulation cost",ylim=(0,27))
a.set_title("The two sides work together",weight="bold",fontsize=13)
a.legend(frameon=False)
for n,c in [(256,orange),(4096,blue)]:
    r=[t for t in read("earlylate-rate") if int(t["n"])==n]
    for k,name,ls in [("gausslog","Squeezed","-"),("compactlog","Confined bound","--")]:
        b.loglog([int(t["h"]) for t in r],[-float(t[k])/log(10) for t in r],ls,
                 color=c,lw=2.1,label=f"{name}, {n}")
b.set(xlabel="Available bins on each side (log scale)",ylabel="Negative log₁₀ error (log scale)")
b.set_title("Longer collection can stop helping",weight="bold",fontsize=13)
b.legend(frameon=False,fontsize=9,loc="lower right")
fig.savefig(ROOT/"earlylate.png",dpi=180)
