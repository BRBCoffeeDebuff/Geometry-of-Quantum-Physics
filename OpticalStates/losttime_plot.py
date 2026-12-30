"""47Y. Sign and time scored together. Block success for a known sign."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,blue,orange,green,gray,ROOT
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,4.3),layout="constrained")
r=[t for t in read("losttime-data") if t["M"]=="2" and t["l"]==t["r"]]
for k,c,t in [("signal",blue,"Wrong sign"),("timing",orange,"Wrong time")]:
    a.plot(range(len(r)),[100*float(z[k]) for z in r],color=c,lw=2,marker="o",label=t)
a.axhline(18.63643,color=gray,ls=":",lw=2,label="Timing floor")
a.set_xticks(range(len(r)),labels=[z["l"]+" / "+z["n"] for z in r])
a.set(xlabel="Window parameter / excitation per mode",ylim=(-1,44),ylabel="Errors per hundred starts")
a.set_title("One pulse, two possible times",weight="bold",fontsize=13)
a.legend(frameon=False,fontsize=10)
for k,c in [("0.3",orange),("0.5",blue),("0.8",green)]:
    r=[z for z in read("losttime-block") if z["a"]==k]
    b.semilogx([int(z["M"]) for z in r],[100*float(z["success"]) for z in r],
               color=c,lw=2,marker="o",label="Amplitude "+k)
    b.axhline(100*float(r[0]["limit"]),color=c,ls=":",lw=1.3)
b.set_xticks([8,32,128,512],labels=["8","32","128","512"])
b.set(xlabel="Possible times (log scale)",ylabel="Correct times per hundred starts",ylim=(27,98))
b.set_title("Location remains uncertain",weight="bold",fontsize=13)
b.legend(frameon=False,fontsize=8,loc="lower center",ncol=3,handlelength=1.2,columnspacing=1.2)
fig.savefig(ROOT/"losttime.png",dpi=180)
