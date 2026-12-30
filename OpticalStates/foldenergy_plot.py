"""43M. Complementary energies and the missing uniform guarantee."""
import matplotlib.pyplot as plt
from common import read,style,ROOT,blue,green,orange,gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(10.6,4.3),layout="constrained")
r=read("foldenergy-collapse")
x=[float(t["delta"]) for t in r]
for key, label, c in [("template_energy","Original",orange),("folded_energy","After folding",blue)]:
    a.loglog(x,[float(t[key]) for t in r], "o-",ms=4,label=label,color=c)
a.invert_xaxis()
a.set(xlabel="Excess phase cost, decreasing", ylabel="Energy in level spacings",
      title="An error of .03535 persists")
a.legend(frameon=False)
r=read("foldenergy-finite")
x=[float(t["delta"]) for t in r]
b.loglog(x,[float(t["raw_bound"]) for t in r],color=green, label="Upper estimate before clipping")
b.loglog(x,[float(t["count_tv"]) for t in r],"o-",color=blue,ms=3,label="Actual count distance")
b.axhline(1,c=gray,ls=":")
b.invert_xaxis()
b.set(title="Bounded energies, two controls", xlabel="Excess phase cost, decreasing",
      ylabel="Total variation or upper estimate")
b.legend(frameon=False,loc="center left",fontsize=9)
fig.savefig(ROOT/"foldenergy.png",dpi=180)
