import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,orange,green

style(plt)
D=[r for r in read("unusedport-data") if r["m"]=="3" and r["device"]=="mixture"]
v=lambda key:[float(r[key]) for r in D]
fig,(a,b)=plt.subplots(1,2,figsize=(9.4,3.9),layout="constrained")
a.plot(v("setting"),v("raw_unused"),label="Fixed arm",lw=2.5,color=orange)
a.plot(v("setting"),v("conditional"),label="Arm chosen from report",lw=2.5,color=blue)
a.set_ylabel("Unused output probability")
a.set_ylim(-.012,.31)
a.set_xlabel("Fraction of runs using exclusion")
a.legend(frameon=False,fontsize=9,loc="upper left")
b.plot(v("conditional"),v("saved"),color=blue,lw=2.5,label="Equal lists and reveals")
S=[r for r in read("unusedport-data") if r["m"]=="3" and r["device"]=="soft"]
b.scatter([float(r["conditional"]) for r in S],[float(r["saved"]) for r in S],
          color=green,s=15,label="Noisy reports")
b.set_xlabel("Unused output with report")
b.set_ylabel("Recording price saved")
b.legend(frameon=False,fontsize=9,loc="upper left")
for ax in [a,b]:
    ax.axhline(0,c="#999999",lw=.7)
    ax.grid(alpha=.15)
fig.suptitle("Three paths and one choice of which arm to leave out",fontsize=14)
fig.savefig(ROOT/"unusedport.png",dpi=155)
