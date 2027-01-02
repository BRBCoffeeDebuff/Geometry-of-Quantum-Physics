import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import style,blue,green,gray,orange,ROOT,read
style(plt)
q=[t for t in read("vacuumvote-data") if t["first_weight"]=="0.6"]
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,4.4),layout="constrained")
cases=["direct","alarm","swap"]
for offset,key,name,c in [(-.25,"match","Reference",blue),(0,"last","Only arm three",orange),(.25,"vac","Vacuum",green)]:
    pts=[next(t for t in q if t["mode"]==case and t["probe"]==("match" if key=="vac" else key)) for case in cases]
    vals=[float(t["first_only"]) if key!="vac" else float(t["vacuum_first"]) for t in pts]
    a.bar(np.arange(3)+offset,vals,width=.24,color=c,label=name)
a.set(xticks=range(3),xticklabels=["Direct","25% preset","Exchange"],ylim=(0,.79),
      ylabel="Only the first lamp lights",title="Identical 60/30/10 reference tests")
a.legend(ncol=3,frameon=False,fontsize=8,loc="upper center")
for c,m,l in [(blue,"direct","Direct"),(green,"alarm","25% preset"),(orange,"swap","Exchange")]:
    u=next(t for t in q if t["mode"]==m)
    r=float(u["vacuum_silent"])
    d=float(u["vacuum_first"])
    b.plot([0,1],[d,d+r],c=c,label=l)
    vals=[t for t in q if t["mode"]==m]
    # Use measured arm-three and matched trials at the known incoming weights.
    b.scatter([0,.6],[float(next(t for t in vals if t["probe"]==k)["first_only"]) for k in ["last","match"]],s=28,c=c)
b.set(xlabel="Incident weight on arm one",ylabel="First report probability",title="A vacuum trial fixes the slope")
b.legend(frameon=False,fontsize=9,loc="upper left")
fig.savefig(ROOT/"vacuumvote.png",dpi=180)
