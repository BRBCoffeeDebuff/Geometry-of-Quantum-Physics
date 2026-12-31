"""47U. A pointer with loss and a retained partner."""
import matplotlib.pyplot as plt
from common import read,style,green,blue,orange,ROOT,gray
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.4,4.3),layout="constrained")
rows=[r for r in read("lostdial-cost") if r["case"]=="0"]
for k,c,name in [("ladder",blue,"All steps"),("binary",orange,"Two neighbors")]:
    a.semilogx([1+float(r["n"]) for r in rows],[100*float(r[k]) for r in rows],
               "o-",color=c,ms=4,label=name)
    a.axhline(100*float(rows[0][k+"_floor"]),color=c,ls=":",lw=2)
a.legend(frameon=False)
a.set(xlabel="1 + mean excitation of each mode (log scale)",ylabel="Errors per hundred starts",ylim=(0,25))
a.set_title("With half the power lost",fontsize=13,weight="bold")
rows=[r for r in read("lostdial-block") if r["case"]=="0"]
b.axhline(100*float(rows[0]["limit"]),color=blue,ls=":",lw=2,label="Full ladder limit")
for k,c,name in [("middle",green,"Middle level"),("square",orange,"Block average")]:
    b.semilogx([int(r["M"]) for r in rows],[100*float(r[k]) for r in rows],
               "o-",color=c,label=name)
b.set_xticks([8,32,128,512],labels=["8","32","128","512"])
b.set(xlabel="Number of consecutive labels (log scale)",ylabel="Errors per hundred starts",ylim=(6.35,7.65))
b.set_title("The easier end levels help less with size",fontsize=12,weight="bold")
b.legend(frameon=False,loc="lower right")
fig.savefig(ROOT/"lostdial.png",dpi=180)
