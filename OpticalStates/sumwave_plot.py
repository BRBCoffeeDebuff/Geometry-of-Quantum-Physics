"""48A. The density price and a uniform error guarantee."""
import matplotlib.pyplot as plt
from common import read,style,blue,green,orange,gray,ROOT
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.5,4.3),layout="constrained")
for step,c in [(1,blue),(2,green)]:
    data=[r for r in read("sumwave-data") if int(r["h"])==step and int(r["r"])>1]
    x=[int(r["M"]) for r in data]
    a.semilogx(x,[float(r["per"]) for r in data],marker="o",color=c,label=f"Step {step}")
    a.axhline(float(data[0]["floor"]),ls=":",lw=1.7,color=c)
    b.loglog(x,[100*float(r["guarantee"]) for r in data],marker="o",color=c,label=f"Step {step}")
a.set(xlabel="Possible time bins (log scale)",ylabel="Mean incident excitation per bin",ylim=(0,1.09))
a.set_title("One packet approaches the minimum",weight="bold",fontsize=13)
a.legend(frameon=False,loc="center right")
data=[r for r in read("sumwave-data") if int(r["h"])==1 and int(r["r"])==1]
b.loglog(x,[100*float(r["guarantee"]) for r in data],ls="--",color=orange,label="Step 1, abrupt ends")
b.set(xlabel="Possible time bins (log scale)",ylabel="Upper bound on error (%) (log scale)",ylim=(.005,70))
b.set_title("A guarantee for every allowed sum",weight="bold",fontsize=13)
b.legend(frameon=False,loc="lower left")
fig.savefig(ROOT/"sumwave.png",dpi=180)
