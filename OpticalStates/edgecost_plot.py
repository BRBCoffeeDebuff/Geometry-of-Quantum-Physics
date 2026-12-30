"""47W. Negative log errors and the cost of excluding one interval."""
from math import log
import matplotlib.pyplot as plt
from common import read,style,blue,green,gray,orange,ROOT
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.7,4.5),layout="constrained")
rows=read("edgecost-data")
x=[float(r["n"]) for r in rows]
for k,c,ls,name in [("compact",blue,"-","Confined wave"),("squeezed",green,"-","Squeezed position"),
                    ("gaussian_bound",green,":","Gaussian upper limit"),
                    ("all_bound",gray,":","Universal upper limit")]:
    a.loglog(x,[-float(r[k])/log(10) for r in rows],ls,color=c,lw=2.4,label=name)
a.set(xlabel="Incident excitation budget (log scale)",ylabel="Negative log₁₀ error (log scale)")
a.set_title("A confined wave eventually pulls ahead",fontsize=12,weight="bold")
a.legend(frameon=False,fontsize=9,loc="upper left")
data=read("edgecost-cut")
for v,c in [(.1,orange),(.01,blue),(.001,green)]:
    rows=[r for r in data if float(r["cut"])==v]
    b.loglog([float(r["n"]) for r in rows],[float(r["partner_cost"]) for r in rows],
             "o-",color=c,label="Exclude "+str(100*v)+"%")
    b.axhline(float(rows[0]["ceiling"]),ls=":",lw=1.6,color=c)
b.set(xlabel="Incident excitation budget (log scale)",ylabel="Partner protocol squared distance (log scale)")
b.set_title("A missing band restores a ceiling",fontsize=12,weight="bold")
b.set_ylim(.23,1600)
b.legend(frameon=False,fontsize=9,loc="lower right")
fig.savefig(ROOT/"edgecost.png",dpi=180)
