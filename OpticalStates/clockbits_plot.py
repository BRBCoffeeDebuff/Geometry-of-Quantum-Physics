"""51U. Fixed memory changes the cost of a late answer."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,green,orange,gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,4),layout="constrained")
rows=read("clockbits-data")
for k,met,col,lab in [(1,"sine",gray,"One record"),(2,"sine",blue,"Two, sine probe"),(3,"binomial",orange,"Three, binomial probe")]:
    q=[r for r in rows if int(r["m"])==2 and int(r["k"])==k and r["method"]==met]
    a.loglog([float(r["B"]) for r in q],[float(r["risk"]) for r in q],"o-",color=col,label=lab)
a.set(title="Two possible times",xlabel="Mean excitation",ylabel="Error of explicit receivers",ylim=(1.e-11,3))
a.legend(frameon=False,fontsize=9,loc="lower left")
rows=[r for r in read("clockbits-rates") if int(r["m"])==2]
for k,col,lab in [("achievable",orange,"Achievable rate"),("upper",blue,"Upper bound"),("unlimited",gray,"Unlimited record")]:
    b.semilogx([int(r["k"]) for r in rows],[float(r[k]) for r in rows],"o-",color=col,label=lab)
b.set(title="A fixed number of records above two",xlabel="Number of possible saved readings",ylabel="Log error reduction per mean excitation",ylim=(0,7))
b.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"clockbits.png",dpi=180)
